# INV-07 - Damaged Stock Processing and Write Offs
# White-box testing - Mutation Testing
# Abhinajan (an414)

import inspect
import io
import textwrap
import unittest

from unittest.mock import patch
from source.inventory.stock import StockManager
from source.inventory.catalogue import ProductCatalogue


class TestStockWriteOffMutation(unittest.TestCase):

    TEST_MODULES = (
        "an414.test.blackbox.equivalence_partitioning.test_stock_write_off",
        "an414.test.blackbox.boundary_value_analysis.test_stock_write_off_bva",
        "an414.test.blackbox.category_partition.test_stock_write_off_cp",
        "an414.test.blackbox.random_testing.test_stock_write_off_random",
        "an414.test.whitebox.statement_testing.test_stock_write_off_statements",
        "an414.test.whitebox.branch_testing.test_stock_write_off_branches",
        "an414.test.whitebox.condition_testing.test_stock_write_off_conditions",
        "an414.test.whitebox.loop_testing.test_stock_write_off_loops"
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
            ("quantity <= 0", "quantity < 0"),
            ("or reason.strip().lower() not in valid_reasons", "or False"),
            ("quantity > batch.quantity or quantity > product.stock",
             "quantity >= batch.quantity or quantity > product.stock"),
            ("product.price * quantity", "product.price"),
            ("batch.damaged_quantity - quantity", "batch.damaged_quantity"),
            ("and item.delivery_reference == delivery_reference", "and True"),
            ("stock_after=product.stock - quantity",
             "stock_after=product.stock"),
            ("quantity=batch.quantity - quantity", "quantity=batch.quantity")
        ]

        for index, (original, replacement) in enumerate(mutations, 1):
            with self.subTest(mutation=index):

                method = StockManager.write_off_stock
                source = textwrap.dedent(inspect.getsource(method))

                self.assertEqual(source.count(original), 1)

                mutated = source.replace(original, replacement, 1)
                namespace = dict(method.__globals__)

                exec(compile(mutated, "mutant", "exec"), namespace)

                with patch.object(
                    StockManager, "write_off_stock",
                    namespace["write_off_stock"]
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