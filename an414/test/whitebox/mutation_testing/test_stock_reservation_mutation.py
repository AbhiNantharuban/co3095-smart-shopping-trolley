# INV-04 - Stock Reservation and Availability Management
# White-box testing - Mutation Testing
# Abhinajan (an414)

import inspect
import io
import textwrap
import unittest
from unittest.mock import patch

from source.inventory.catalogue import ProductCatalogue
from source.inventory.stock import StockManager


class TestStockReservationMutation(unittest.TestCase):

    TEST_MODULES = (
        "blackbox.equivalence_partitioning.test_batch_tracking",
        "blackbox.equivalence_partitioning.test_stock_reservation",
        "blackbox.boundary_value_analysis.test_stock_reservation_bva",
        "blackbox.category_partition.test_stock_reservation_cp",
        "blackbox.random_testing.test_stock_reservation_random",
        "whitebox.branch_testing.test_stock_availability_branches",
        "whitebox.branch_testing.test_stock_reservation_branches",
        "whitebox.condition_testing.test_stock_reservation_conditions",
        "whitebox.loop_testing.test_stock_reservation_loops",
        "whitebox.statement_testing.test_stock_reservation_statements"
    )

    def run_existing_tests(self):
        # load existing INV-04 tests to evaluate each mutant
        suite = unittest.TestSuite()

        for module in self.TEST_MODULES:
            suite.addTests(
                unittest.defaultTestLoader.loadTestsFromName(
                    "an414.test." + module
                )
            )

        return unittest.TextTestRunner(
            stream = io.StringIO(), verbosity = 0
        ).run(suite)

    def assert_mutant_killed(
        self, mutation_id, owner, method_name,
        original, replacement, expected_killer
    ):
        method = getattr(owner, method_name)

        source = textwrap.dedent(inspect.getsource(method))

        self.assertEqual(
            source.count(original), 1,
            "Mutation target must occur exactly once"
        )

        mutated_source = source.replace(original, replacement, 1)

        namespace = dict(method.__globals__)

        exec(compile(mutated_source, mutation_id, "exec"), namespace)

        # temporarily modify the method without changing the source file
        with patch.object(owner, method_name, namespace[method_name]):
            result = self.run_existing_tests()

        failed_tests = [
            test.id()
            for test, details in result.failures + result.errors
        ]

        killed = any(
            expected_killer in test_id for test_id in failed_tests
        )

        print(
            f"\n{mutation_id}: "
            f"{'KILLED' if killed else 'NOT CONFIRMED'} | "
            f"Tests: {result.testsRun} | "
            f"Failures: {len(result.failures)} | "
            f"Errors: {len(result.errors)}",
            flush = True
        )

        self.assertTrue(
            killed,
            f"{mutation_id} was not detected by {expected_killer}"
        )

    def test_mt00_original_implementation(self):
        result = self.run_existing_tests()

        self.assertGreater(result.testsRun, 0)
        self.assertTrue(result.wasSuccessful())

        print(f"\nBaseline: {result.testsRun} tests passed", flush = True)

    def test_mt01_selected_mutants(self):

        mutants = [
            # incorrectly allow zero reservation quantities
            (
                "MT-01", StockManager, "_validate_reservation_request",
                "quantity <= 0", "quantity < 0",
                "test_bva01_reservation_below_minimum"
            ),

            # incorrectly accept invalid trolley identifiers
            (
                "MT-02", StockManager, "_validate_reservation_request",
                'r"[A-Za-z0-9][A-Za-z0-9_-]*"', 'r".*"',
                "test_ep05_invalid_identifiers"
            ),

            # allow reservations for inactive products
            (
                "MT-03", StockManager, "reserve_stock",
                "if not product.active:", "if False:",
                "test_ep07_inactive_product"
            ),

            # permit reservations exceeding available stock
            (
                "MT-04", StockManager, "reserve_stock",
                "if remaining > 0:", "if False:",
                "test_ep08_insufficient_available_stock"
            ),

            # incorrectly exclude stock expiring today
            (
                "MT-05", StockManager, "_batch_availability",
                "batch.expiry_date < today",
                "batch.expiry_date <= today",
                "test_bva14_expiry_date_boundary"
            ),

            # ignore existing reservations
            (
                "MT-06", StockManager, "_batch_availability",
                "- batch.reserved_quantity", "- 0",
                "test_ep01_valid_reservation"
            ),

            # ignore damaged stock
            (
                "MT-07", StockManager, "_batch_availability",
                "- batch.damaged_quantity", "- 0",
                "test_ep12_damaged_batch_excluded"
            ),

            # remove expiry-based stock rotation
            (
                "MT-08", StockManager, "reserve_stock",
                "batch.expiry_date or date.max", "date.max",
                "test_ep02_reservation_across_batches"
            ),

            # incorrectly reject a complete release
            (
                "MT-09", StockManager, "release_stock",
                "quantity > previous.quantity",
                "quantity >= previous.quantity",
                "test_bva11_release_at_maximum"
            ),

            # retain fully released reservations
            (
                "MT-10", ProductCatalogue, "_record_reservation",
                "if reservation.quantity == 0:", "if False:",
                "test_ep09_partial_and_full_release"
            )
        ]

        for mutant in mutants:
            with self.subTest(mutation = mutant[0]):
                self.assert_mutant_killed(*mutant)


if __name__ == "__main__":
    unittest.main()