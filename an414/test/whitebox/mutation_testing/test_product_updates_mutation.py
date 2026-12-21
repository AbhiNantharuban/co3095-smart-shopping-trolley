# INV-02 - Controlled Product Information Updates
# White-box testing - Mutation Testing
# Abhinajan (an414)

import importlib
import inspect
import io
import unittest

from contextlib import ExitStack
from unittest.mock import patch

from source.inventory.catalogue import ProductCatalogue


class TestProductUpdatesMutation(unittest.TestCase):

    TEST_MODULES = [
        "blackbox.equivalence_partitioning.test_product_updates",
        "blackbox.boundary_value_analysis.test_product_updates_bva",
        "blackbox.category_partition.test_product_updates_cp",
        "blackbox.random_testing.test_product_updates_random",
        "whitebox.statement_testing.test_product_updates_statement",
        "whitebox.branch_testing.test_product_update_branches",
        "whitebox.condition_testing.test_product_updates_conditions",
        "whitebox.symbolic_execution.test_product_updates_symbolic",
        "whitebox.concolic_testing.test_product_updates_concolic"
    ]

    def run_suite(self, catalogue_class):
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

        # introduce faults into individual update restrictions
        mutations = [
            ("MT01", "if not changes:", "if False:"),
            ("MT02", "if not set(changes).issubset(self.EDITABLE_FIELDS):",
             "if False:"),
            ("MT03", "if max_stock < stock:", "if max_stock <= stock:"),
            ("MT04", "if updated.barcode in self._products:", "if False:"),
            ("MT05", "if original.reserved_stock > 0:", "if False:"),
            ("MT06", "and original.reserved_stock > 0", "and False"),
            ("MT07", "if updated == original:", "if False:"),
            ("MT08", "self._update_history.append(record)", "pass"),
            ("MT09", "del self._products[current_barcode]", "pass"),
            ("MT10", "if type(active) is not bool:", "if False:")
        ]

        for mutation_id, target, replacement in mutations:
            with self.subTest(mutation = mutation_id):
                self.assertEqual(original.count(target), 1)

                mutated = original.replace(target, replacement, 1)

                namespace = dict(vars(importlib.import_module(
                    "source.inventory.catalogue"
                )))

                # execute the mutant without changing the source file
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