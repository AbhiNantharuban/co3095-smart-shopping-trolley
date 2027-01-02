"""Mutation testing for BPP_01.

User Story: Basket Management and Product Scanning
Testing Technique: White-box Mutation Testing
Author: Delix Chacko (dc459)
"""

import importlib
import inspect
import io
import unittest
from unittest.mock import patch

from source.basket.basket import Basket

class TestBPP01MutationTesting(unittest.TestCase):
    """Evaluate the ability of existing tests to detect faults."""

    TEST_MODULES = (
        "dc459.test.blackbox.equivalence_partitioning.test_bpp01_ep",
        "dc459.test.blackbox.boundary_value_analysis.test_bpp01_bva",
        "dc459.test.blackbox.category_partition.test_bpp01_cp",
        "dc459.test.blackbox.random_testing.test_bpp01_random",
        "dc459.test.whitebox.statement_testing.test_bpp01_statement",
        "dc459.test.whitebox.branch_testing.test_bpp01_branch",
        "dc459.test.whitebox.condition_testing.test_bpp01_condition",
        "dc459.test.whitebox.loop_testing.test_bpp01_loop"
    )

    def setUp(self):
        """Retrieve the original Basket class source code."""

        self.original_source = inspect.getsource(Basket)

    def run_existing_tests(self, basket_class):
        """Execute existing tests using the supplied Basket class."""

        modules = [
            importlib.import_module(name)
            for name in self.TEST_MODULES
        ]

        suite = unittest.TestSuite()

        for module in modules:
            suite.addTests(
                unittest.defaultTestLoader.loadTestsFromModule(
                    module
                )
            )

        patches = []

        try:
            for module in modules:
                replacement = patch.object(
                    module, "Basket", basket_class
                )

                replacement.start()
                patches.append(replacement)

            output = io.StringIO()

            runner = unittest.TextTestRunner(
                stream=output,
                verbosity=0
            )

            result = runner.run(suite)

            return result

        finally:
            for replacement in reversed(patches):
                replacement.stop()

    def assert_mutant_killed(
        self, mutation_id, original, replacement
    ):
        """Create a mutant and check whether tests detect it."""

        # Select the specific BPP-01 method being tested.
        if mutation_id == "MT-07":
            target_method = Basket.get_items
        else:
            target_method = Basket.add_product

        method_source = inspect.getsource(target_method)

        self.assertEqual(
            method_source.count(original),
            1,
            "Mutation target must occur exactly once "
            "within the selected method."
        )

        mutated_method = method_source.replace(
            original, replacement, 1
        )

        self.assertEqual(
            self.original_source.count(method_source),
            1,
            "Target method must occur exactly once."
        )

        mutated_source = self.original_source.replace(
            method_source, mutated_method, 1
        )

        namespace = dict(
            vars(importlib.import_module(
                "source.basket.basket"
            ))
        )

        exec(
            compile(
                mutated_source,
                f"<{mutation_id}>",
                "exec"
            ),
            namespace
        )

        mutated_basket = namespace["Basket"]

        result = self.run_existing_tests(mutated_basket)

        failures = len(result.failures)
        errors = len(result.errors)

        killed = not result.wasSuccessful()

        status = "KILLED" if killed else "SURVIVED"

        print(
            f"\n{mutation_id}: {status} | "
            f"Tests: {result.testsRun} | "
            f"Failures: {failures} | "
            f"Errors: {errors}",
            flush=True
        )

        self.assertTrue(
            killed,
            f"{mutation_id} survived the existing tests."
        )

    def test_mt00_original_baseline(self):
        """MT-00: Original implementation passes existing tests."""

        result = self.run_existing_tests(Basket)

        print(
            f"\nBaseline: {result.testsRun} tests | "
            f"Failures: {len(result.failures)} | "
            f"Errors: {len(result.errors)}",
            flush=True
        )

        self.assertGreater(result.testsRun, 0)
        self.assertTrue(result.wasSuccessful())

    def test_mt01_zero_quantity_mutation(self):
        """MT-01: Detect incorrect zero quantity acceptance."""

        self.assert_mutant_killed(
            "MT-01",
            "type(quantity) != int or quantity <= 0",
            "type(quantity) != int or quantity < 0"
        )

    def test_mt02_barcode_validation_mutation(self):
        """MT-02: Detect weakened barcode validation."""

        self.assert_mutant_killed(
            "MT-02",
            "not barcode.isascii() or not barcode.isdigit()",
            "not barcode.isascii() and not barcode.isdigit()"
        )

    def test_mt03_stock_limit_mutation(self):
        """MT-03: Detect incorrect stock limit enforcement."""

        self.assert_mutant_killed(
            "MT-03",
            "new_quantity > stock",
            "new_quantity > stock + 1"
        )

    def test_mt04_maximum_quantity_mutation(self):
        """MT-04: Detect incorrect maximum quantity enforcement."""

        self.assert_mutant_killed(
            "MT-04",
            "new_quantity > max_quantity",
            "new_quantity > max_quantity + 1"
        )

    def test_mt05_availability_mutation(self):
        """MT-05: Detect weakened product availability validation."""

        self.assert_mutant_killed(
            "MT-05",
            "not available or stock == 0",
            "not available and stock == 0"
        )

    def test_mt06_quantity_accumulation_mutation(self):
        """MT-06: Detect incorrect repeated scan behaviour."""

        self.assert_mutant_killed(
            "MT-06",
            "new_quantity = existing_quantity + quantity",
            "new_quantity = quantity"
        )

    def test_mt07_data_protection_mutation(self):
        """MT-07: Detect exposure of internal basket data."""

        self.assert_mutant_killed(
            "MT-07",
            "barcode: item.copy()",
            "barcode: item"
        )


if __name__ == "__main__":
    unittest.main()
