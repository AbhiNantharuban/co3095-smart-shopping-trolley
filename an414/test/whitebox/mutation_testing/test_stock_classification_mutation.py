# INV-06 - Intelligent Stock Availability Classification
# White-box testing - Mutation Testing
# Abhinajan (an414)

import inspect
import io
import textwrap
import unittest

from unittest.mock import patch
from source.inventory.stock_analysis import StockAnalysis


class TestStockClassificationMutation(unittest.TestCase):

    TEST_MODULES = (
        "an414.test.blackbox.equivalence_partitioning.test_stock_classification",
        "an414.test.blackbox.boundary_value_analysis.test_stock_classification_bva",
        "an414.test.blackbox.category_partition.test_stock_classification_cp",
        "an414.test.blackbox.random_testing.test_stock_classification_random",
        "an414.test.whitebox.statement_testing.test_stock_classification_statements",
        "an414.test.whitebox.branch_testing.test_stock_classification_branches",
        "an414.test.whitebox.condition_testing.test_stock_classification_conditions",
        "an414.test.whitebox.loop_testing.test_stock_classification_loops"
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
                "_classify_availability",
                "quantity == 0",
                "quantity < 0"
            ),
            (
                "_classify_availability",
                "quantity <= critical_threshold",
                "quantity < critical_threshold"
            ),
            (
                "_classify_availability",
                "quantity < reorder_threshold",
                "quantity <= reorder_threshold"
            ),
            (
                "_classify_availability",
                "if not active:",
                "if False:"
            ),
            (
                "_validate_thresholds",
                "not 1 <= reorder_threshold <= product.max_stock",
                "not 0 <= reorder_threshold <= product.max_stock"
            ),
            (
                "_validate_thresholds",
                "not 0 <= critical_threshold < reorder_threshold",
                "not 0 <= critical_threshold <= reorder_threshold"
            ),
            (
                "_validate_stock_information",
                "if batch.reserved_quantity + batch.damaged_quantity > batch.quantity:",
                "if False:"
            ),
            (
                "_validate_stock_information",
                "if total != product.stock or reserved != product.reserved_stock:",
                "if False:"
            ),
            (
                "get_stock_availability",
                "forecast = available + incoming - expected_demand",
                "forecast = available + incoming"
            ),
            (
                "get_stock_availability",
                "incoming = expected_incoming if product.active else 0",
                "incoming = expected_incoming"
            )
        ]

        for index, (name, original, replacement) in enumerate(
            mutations, start=1
        ):
            mutation_id = f"MT-{index:02d}"

            with self.subTest(mutation=mutation_id):
                method = getattr(StockAnalysis, name)
                source = textwrap.dedent(inspect.getsource(method))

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