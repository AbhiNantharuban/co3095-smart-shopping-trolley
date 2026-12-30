# INV-05 - Batch Expiry Tracking and Stock Rotation
# White-box testing - Mutation Testing
# Abhinajan (an414)

import inspect
import io
import textwrap
import unittest

from unittest.mock import patch
from source.inventory.stock_analysis import StockAnalysis


class TestBatchExpiryMutation(unittest.TestCase):

    TEST_MODULES = (
        "an414.test.blackbox.equivalence_partitioning.test_batch_expiry",
        "an414.test.blackbox.boundary_value_analysis.test_batch_expiry_bva",
        "an414.test.blackbox.category_partition.test_batch_expiry_cp",
        "an414.test.blackbox.random_testing.test_batch_expiry_random",
        "an414.test.whitebox.statement_testing.test_batch_expiry_statements",
        "an414.test.whitebox.branch_testing.test_batch_expiry_branches",
        "an414.test.whitebox.condition_testing.test_batch_expiry_conditions",
        "an414.test.whitebox.loop_testing.test_batch_expiry_loops"
    )

    def run_existing_tests(self):
        suite = unittest.defaultTestLoader.loadTestsFromNames(
            self.TEST_MODULES
        )

        return unittest.TextTestRunner(
            stream=io.StringIO(), verbosity=0
        ).run(suite)

    def test_mt00_original_implementation(self):
        result = self.run_existing_tests()

        self.assertGreater(result.testsRun, 0)
        self.assertTrue(result.wasSuccessful())

        print(f"\nBaseline: {result.testsRun} tests passed")

    def test_mt01_selected_mutants(self):
        self.assertTrue(self.run_existing_tests().wasSuccessful())

        mutations = [
            (
                "_classify_batch",
                "if days < 0:",
                "if days <= 0:"
            ),
            (
                "_classify_batch",
                "elif days <= warning_days:",
                "elif days < warning_days:"
            ),
            (
                "_classify_batch",
                "if product.expiry_required or product.is_perishable:",
                "if False:"
            ),
            (
                "get_expiry_statuses",
                "warning_days < 0",
                "warning_days < -1"
            ),
            (
                "get_batch_expiry",
                "if result.batch_id == batch_id.strip()",
                "if True"
            ),
            (
                "_batch_quantities",
                "batch.quantity - batch.damaged_quantity",
                "batch.quantity"
            ),
            (
                "_batch_quantities",
                "usable - batch.reserved_quantity",
                "usable"
            ),
            (
                "get_rotation_batches",
                "if available > 0:",
                "if available >= 0:"
            ),
            (
                "_affected_reservations",
                "result.status in (",
                "result.status not in ("
            ),
            (
                "get_expiry_report",
                "unusable_stock = total - usable",
                "unusable_stock = 0"
            )
        ]

        for index, (name, original, replacement) in enumerate(
            mutations, start=1
        ):
            mutation_id = f"MT-{index:02d}"

            with self.subTest(mutation=mutation_id):
                method = getattr(StockAnalysis, name)

                source = textwrap.dedent(
                    inspect.getsource(method)
                )

                self.assertEqual(source.count(original), 1)

                mutated = source.replace(original, replacement, 1)
                namespace = dict(method.__globals__)

                exec(compile(mutated, mutation_id, "exec"), namespace)

                with patch.object(
                    StockAnalysis, name, namespace[name]
                ):
                    result = self.run_existing_tests()

                killed = not result.wasSuccessful()

                print(
                    f"\n{mutation_id}: "
                    f"{'KILLED' if killed else 'SURVIVED'} | "
                    f"Tests: {result.testsRun} | "
                    f"Failures: {len(result.failures)} | "
                    f"Errors: {len(result.errors)}"
                )

                self.assertTrue(killed, f"{mutation_id} survived")


if __name__ == "__main__":
    unittest.main()