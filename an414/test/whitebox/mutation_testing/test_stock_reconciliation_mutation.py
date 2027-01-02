# INV-08 - Inventory Discrepancy Reconciliation
# White-box testing - Mutation Testing
# Abhinajan (an414)

import inspect
import io
import textwrap
import unittest

from unittest.mock import patch
from source.inventory.stock import StockManager


class TestStockReconciliationMutation(unittest.TestCase):

    TEST_MODULES = (
        "an414.test.blackbox.equivalence_partitioning.test_stock_reconciliation",
        "an414.test.blackbox.boundary_value_analysis.test_stock_reconciliation_bva",
        "an414.test.blackbox.category_partition.test_stock_reconciliation_cp",
        "an414.test.blackbox.random_testing.test_stock_reconciliation_random",
        "an414.test.whitebox.statement_testing.test_stock_reconciliation_statements",
        "an414.test.whitebox.branch_testing.test_stock_reconciliation_branches",
        "an414.test.whitebox.condition_testing.test_stock_reconciliation_conditions",
        "an414.test.whitebox.loop_testing.test_stock_reconciliation_loops"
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
            ("physical_count < 0", "physical_count <= 0"),
            ("new_stock > product.max_stock",
             "new_stock >= product.max_stock"),
            ("abs(discrepancy) > approval_threshold",
             "abs(discrepancy) >= approval_threshold"),
            ("and not approved", "and True"),
            ("physical_count < batch.reserved_quantity + batch.damaged_quantity",
             "physical_count < batch.reserved_quantity"),
            ("physical_count - batch.quantity",
             "batch.quantity - physical_count"),
            ("product.price * discrepancy", "product.price"),
            ("and item.delivery_reference == delivery_reference.strip()",
             "and True")
        ]

        for index, (original, replacement) in enumerate(mutations, 1):
            with self.subTest(mutation=index):
                method = StockManager.reconcile_stock
                source = textwrap.dedent(inspect.getsource(method))

                self.assertEqual(source.count(original), 1)

                mutated = source.replace(original, replacement, 1)
                namespace = dict(method.__globals__)

                exec(compile(mutated, "mutant", "exec"), namespace)

                with patch.object(
                    StockManager, "reconcile_stock",
                    namespace["reconcile_stock"]
                ):
                    result = self.run_existing_tests()

                killed = not result.wasSuccessful()

                print(
                    f"\nMT-{index:02d}: "
                    f"{'KILLED' if killed else 'SURVIVED'} | "
                    f"Tests: {result.testsRun} | "
                    f"Failures: {len(result.failures)} | "
                    f"Errors: {len(result.errors)}"
                )

                self.assertTrue(killed)


if __name__ == "__main__":
    unittest.main()