# test_stock_replenishment_mutation.py
# INV-03 - Stock Replenishment and Capacity Validation
# White-box testing - Mutation Testing
# Abhinajan (an414)

import inspect
import io
import textwrap
import unittest

from unittest.mock import patch
from source.inventory.catalogue import ProductCatalogue
from source.inventory.stock import StockManager


class TestStockReplenishmentMutation(unittest.TestCase):

    # existing INV-03 test suites used to evaluate the mutants
    TEST_MODULES = (
        "an414.test.blackbox.equivalence_partitioning.test_stock_replenishment",
        "an414.test.blackbox.boundary_value_analysis.test_stock_replenishment_bva",
        "an414.test.blackbox.category_partition.test_stock_replenishment_cp",
        "an414.test.blackbox.random_testing.test_stock_replenishment_random",
        "an414.test.whitebox.statement_testing.test_stock_replenishment_statement",
        "an414.test.whitebox.branch_testing.test_stock_replenishment_branches",
        "an414.test.whitebox.condition_testing.test_stock_replenishment_conditions"
    )

    def run_existing_tests(self):
        # load the existing INV-03 tests
        suite = unittest.TestSuite()

        for module_name in self.TEST_MODULES:
            suite.addTests(
                unittest.defaultTestLoader.loadTestsFromName(module_name)
            )

        # collect test results without printing every individual test
        output = io.StringIO()

        runner = unittest.TextTestRunner(
            stream = output,
            verbosity = 0
        )

        return runner.run(suite)

    def assert_mutant_killed(
        self,
        mutation_id,
        original,
        replacement,
        expected_killer,
        owner = StockManager,
        method_name = "replenish_stock"
    ):
        # retrieve the original method source code
        method = getattr(owner, method_name)

        original_source = textwrap.dedent(
            inspect.getsource(method)
        )

        # ensure the mutation targets exactly one expression
        self.assertEqual(
            original_source.count(original),
            1,
            "Mutation target must occur exactly once"
        )

        # introduce one deliberate defect
        mutated_source = original_source.replace(
            original, replacement, 1
        )

        # compile the mutated method in an isolated namespace
        namespace = dict(method.__globals__)

        exec(
            compile(mutated_source, mutation_id, "exec"),
            namespace
        )

        mutated_method = namespace[method_name]

        # temporarily replace the original method in memory
        # the real source file remains unchanged
        with patch.object(owner, method_name, mutated_method):
            result = self.run_existing_tests()

        # identify which existing tests detected the mutation
        failed_tests = [
            test.id()
            for test, details in result.failures + result.errors
        ]

        killed = any(
            expected_killer in test_id
            for test_id in failed_tests
        )

        print(
            f"\n{mutation_id}: "
            f"{'KILLED' if killed else 'NOT CONFIRMED'} | "
            f"Tests: {result.testsRun} | "
            f"Failures: {len(result.failures)} | "
            f"Errors: {len(result.errors)}",
            flush = True
        )

        # confirm the intended test detected the introduced defect
        self.assertTrue(
            killed,
            f"{mutation_id} was not detected by {expected_killer}"
        )

    def test_mt00_original_implementation(self):
        # the unmodified implementation must pass the existing tests
        result = self.run_existing_tests()

        self.assertGreater(result.testsRun, 0)
        self.assertTrue(result.wasSuccessful())

        print(
            f"\nBaseline: {result.testsRun} tests passed",
            flush = True
        )

    def test_mt01_zero_quantity_mutation(self):
        # allow zero quantity incorrectly
        self.assert_mutant_killed(
            "MT-01",
            "quantity <= 0",
            "quantity < 0",
            "test_bva02_below_minimum_quantity"
        )

    def test_mt02_capacity_boundary_mutation(self):
        # incorrectly reject a delivery exactly at capacity
        self.assert_mutant_killed(
            "MT-02",
            "new_stock > product.max_stock",
            "new_stock >= product.max_stock",
            "test_bva06_at_capacity"
        )

    def test_mt03_inactive_product_mutation(self):
        # remove the inactive product restriction
        self.assert_mutant_killed(
            "MT-03",
            "if not product.active:",
            "if False:",
            "test_ep05_inactive_product"
        )

    def test_mt04_duplicate_delivery_mutation(self):
        # allow duplicate delivery references
        self.assert_mutant_killed(
            "MT-04",
            "if self.catalogue.has_delivery_reference(delivery_reference):",
            "if False:",
            "test_ep10_duplicate_delivery"
        )

    def test_mt05_supplier_validation_mutation(self):
        # remove the empty supplier name check
        self.assert_mutant_killed(
            "MT-05",
            "or not supplier.strip()",
            "or False",
            "test_ep08_invalid_supplier"
        )

    def test_mt06_batch_validation_mutation(self):
        # accept invalid batch identifier characters
        self.assert_mutant_killed(
            "MT-06",
            'r"[A-Za-z0-9][A-Za-z0-9_-]*"',
            'r".*"',
            "test_ep12_invalid_batch_identifier"
        )

    def test_mt07_expiry_boundary_mutation(self):
        # incorrectly reject products expiring today
        self.assert_mutant_killed(
            "MT-07",
            "expiry_date < date.today()",
            "expiry_date <= date.today()",
            "test_bva09_expiry_today"
        )

    def test_mt08_expiry_requirement_mutation(self):
        # remove mandatory expiry tracking
        self.assert_mutant_killed(
            "MT-08",
            "if product.is_perishable or product.expiry_required:",
            "if False:",
            "test_ep13_missing_perishable_expiry"
        )

    def test_mt09_stock_accumulation_mutation(self):
        # replace existing stock instead of increasing it
        self.assert_mutant_killed(
            "MT-09",
            "new_stock = product.stock + quantity",
            "new_stock = quantity",
            "test_ep17_multiple_successful_deliveries"
        )

    def test_mt10_delivery_record_mutation(self):
        # update stock without recording the delivery
        self.assert_mutant_killed(
            "MT-10",
            "self._delivery_records[record.delivery_reference] = record",
            "pass",
            "test_ep01_valid_perishable_delivery",
            owner = ProductCatalogue,
            method_name = "_record_replenishment"
        )


if __name__ == "__main__":
    unittest.main()