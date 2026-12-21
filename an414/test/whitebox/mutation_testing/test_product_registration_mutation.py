# INV-01 - Product Registration and Validation
# White-box testing - Mutation Testing
# Abhinajan (an414)

import importlib
import inspect
import io
import unittest

from contextlib import ExitStack
from unittest.mock import patch

from source.inventory.catalogue import ProductCatalogue


class TestProductRegistrationMutation(unittest.TestCase):

    TEST_MODULES = [
        "blackbox.equivalence_partitioning.test_product_registration",
        "blackbox.boundary_value_analysis.test_product_registration_bva",
        "blackbox.category_partition.test_product_registration_cp",
        "blackbox.random_testing.test_product_registration_random",
        "whitebox.statement_testing.test_product_registration_statement",
        "whitebox.branch_testing.test_product_registration_branches",
        "whitebox.condition_testing.test_product_registration_conditions",
        "whitebox.symbolic_execution.test_product_registration_symbolic",
        "whitebox.concolic_testing.test_product_registration_concolic"
    ]

    def run_suite(self, catalogue_class):
        # run the registration tests with the supplied implementation
        suite = unittest.TestSuite()

        with ExitStack() as stack:
            for name in self.TEST_MODULES:
                module = importlib.import_module("an414.test." + name)

                stack.enter_context(
                    patch.object(module, "ProductCatalogue", catalogue_class)
                )

                suite.addTests(
                    unittest.defaultTestLoader.loadTestsFromModule(module)
                )

            runner = unittest.TextTestRunner(stream = io.StringIO())

            return runner.run(suite)

    def test_original_implementation(self):
        result = self.run_suite(ProductCatalogue)

        print(f"\nBaseline: {result.testsRun} tests")

        self.assertGreater(result.testsRun, 0)
        self.assertTrue(result.wasSuccessful())

    def test_selected_mutants(self):
        original = inspect.getsource(ProductCatalogue)

        # introduce one fault at a time into the catalogue
        mutations = [
            ("MT01", "not barcode.isascii()", "False"),
            ("MT02", "not barcode.isdigit()", "False"),
            ("MT03", "not name.strip()", "False"),
            ("MT04", "validated_price <= 0", "validated_price < 0"),
            ("MT05", "max_stock <= 0", "max_stock < 0"),
            ("MT06", "if is_perishable and not expiry_required:", "if False:"),
            ("MT07", "if product.barcode in self._products:", "if False:"),
            ("MT08", "category.strip().lower() not in self.VALID_CATEGORIES", "False")
        ]

        for mutation_id, target, replacement in mutations:
            with self.subTest(mutation = mutation_id):
                self.assertEqual(original.count(target), 1)

                mutated = original.replace(target, replacement, 1)

                namespace = dict(vars(importlib.import_module(
                    "source.inventory.catalogue"
                )))

                # execute the mutant in memory without modifying production code
                exec(compile(mutated, "<" + mutation_id + ">", "exec"), namespace)

                result = self.run_suite(namespace["ProductCatalogue"])

                killed = not result.wasSuccessful()

                print(
                    f"\n{mutation_id}: "
                    f"{'KILLED' if killed else 'SURVIVED'} | "
                    f"Tests: {result.testsRun} | "
                    f"Failures: {len(result.failures)} | "
                    f"Errors: {len(result.errors)}"
                )

                self.assertGreater(result.testsRun, 0)
                self.assertTrue(killed, mutation_id + " survived")


if __name__ == "__main__":
    unittest.main()