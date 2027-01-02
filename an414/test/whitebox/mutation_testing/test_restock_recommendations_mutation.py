# INV-09 - Automated Restock Recommendations
# White-box testing - Mutation Testing
# Abhinajan (an414)

import inspect
import io
import textwrap
import unittest

from unittest.mock import patch
from source.inventory.stock_analysis import StockAnalysis


class TestRestockRecommendationsMutation(unittest.TestCase):

    TEST_MODULES = (
        "an414.test.blackbox.equivalence_partitioning.test_restock_recommendations",
        "an414.test.blackbox.boundary_value_analysis.test_restock_recommendations_bva",
        "an414.test.blackbox.category_partition.test_restock_recommendations_cp",
        "an414.test.blackbox.random_testing.test_restock_recommendations_random",
        "an414.test.whitebox.statement_testing.test_restock_recommendations_statements",
        "an414.test.whitebox.branch_testing.test_restock_recommendations_branches",
        "an414.test.whitebox.condition_testing.test_restock_recommendations_conditions",
        "an414.test.whitebox.loop_testing.test_restock_recommendations_loops"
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
            ("sales < 0", "sales <= 0"),
            ("rounding=ROUND_CEILING", 'rounding="ROUND_FLOOR"'),
            ("lead_time_demand + safety_stock", "lead_time_demand"),
            ("target - available - expected_incoming", "target - available"),
            ("minimum_order_quantity < 1", "minimum_order_quantity < 0"),
            ("elif capacity < 0:", "elif capacity <= 0:"),
            ("max(required, minimum_order_quantity) > capacity",
             "max(required, minimum_order_quantity) >= capacity"),
            ("recommended = max(required, minimum_order_quantity)",
             "recommended = required")
        ]

        for index, (original, replacement) in enumerate(mutations, 1):
            with self.subTest(mutation=index):
                method = StockAnalysis.recommend_restock
                source = textwrap.dedent(inspect.getsource(method))

                self.assertEqual(source.count(original), 1)

                mutated = source.replace(original, replacement, 1)
                namespace = dict(method.__globals__)

                exec(compile(mutated, "mutant", "exec"), namespace)

                with patch.object(
                    StockAnalysis, "recommend_restock",
                    namespace["recommend_restock"]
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