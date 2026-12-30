# INV-06 - Intelligent Stock Availability Classification
# Black-box testing - Category Partitioning
# Abhinajan (an414)

import unittest

from source.inventory.catalogue import ProductCatalogue
from source.inventory.stock import StockManager
from source.inventory.stock_analysis import StockAnalysis


class TestStockClassificationCP(unittest.TestCase):

    def test_cp01_stock_and_forecast_categories(self):

        # active, stock, incoming, demand, current, projected
        cases = [
            (True, 0, 0, 0, "OUT_OF_STOCK", "OUT_OF_STOCK"),
            (True, 5, 30, 0, "CRITICALLY_LOW", "SUFFICIENT"),
            (True, 15, 0, 10, "BELOW_REORDER_THRESHOLD", "CRITICALLY_LOW"),
            (True, 30, 0, 40, "SUFFICIENT", "OUT_OF_STOCK"),
            (True, 40, 10, 5, "SUFFICIENT", "SUFFICIENT"),
            (False, 30, 20, 0, "INACTIVE", "INACTIVE"),
            (True, 5, 10, 0, "CRITICALLY_LOW", "BELOW_REORDER_THRESHOLD")
        ]

        barcode = "1234567890123"

        for active, stock, incoming, demand, current, projected in cases:
            with self.subTest(case=(active, stock, incoming, demand)):
                catalogue = ProductCatalogue()
                manager = StockManager(catalogue)
                analysis = StockAnalysis(catalogue)

                catalogue.register_product(
                    barcode, "Rice", "pantry",
                    2.50, 100, False, False
                )

                if stock:
                    manager.replenish_stock(
                        barcode, stock, "Supplier",
                        "DEL-001", "BATCH-001"
                    )

                if not active:
                    catalogue.update_product(barcode, active=False)

                report = analysis.get_stock_availability(
                    barcode,
                    expected_incoming=incoming,
                    expected_demand=demand
                )

                self.assertEqual(report.current_status, current)
                self.assertEqual(report.projected_status, projected)


if __name__ == "__main__":
    unittest.main()