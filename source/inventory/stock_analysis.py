# INV-05 - Batch Expiry Tracking and Stock Rotation
# Abhinajan (an414)

import re
from dataclasses import dataclass
from datetime import date


@dataclass(frozen = True)
class BatchExpiry:
    # stores the expiry information for a stock batch
    barcode: str
    batch_id: str
    delivery_reference: str
    expiry_date: date | None
    status: str
    days_until_expiry: int | None
    warning: str | None


class StockAnalysis:

    def __init__(self, catalogue):
        self.catalogue = catalogue

    def _classify_batch(self, product, batch, today, warning_days):
        # identify batches without an expiry date
        if batch.expiry_date is None:
            days = None

            if product.expiry_required or product.is_perishable:
                status = "MISSING_EXPIRY"
                warning = "Required expiry date is missing"
            else:
                status = "NON_PERISHABLE"
                warning = None

        else:
            # validate the stored expiry date
            if type(batch.expiry_date) is not date:
                raise ValueError("Invalid expiry date")

            days = (batch.expiry_date - today).days

            # classify the batch based on its remaining shelf life
            if days < 0:
                status = "EXPIRED"
                warning = "Batch has expired"

            elif days <= warning_days:
                status = "APPROACHING_EXPIRY"
                warning = "Batch is approaching expiry"

            else:
                status = "VALID"
                warning = None

        return BatchExpiry(
            barcode = batch.barcode,
            batch_id = batch.batch_id,
            delivery_reference = batch.delivery_reference,
            expiry_date = batch.expiry_date,
            status = status,
            days_until_expiry = days,
            warning = warning
        )

    # retrieve expiry information for all batches of a product
    def get_expiry_statuses(
        self, barcode, warning_days = 3, as_of = None
    ):
        batches = self.catalogue.get_batches(barcode)
        product = self.catalogue.get_product(barcode)

        if type(warning_days) is not int or warning_days < 0:
            raise ValueError("Invalid expiry warning period")

        today = date.today() if as_of is None else as_of

        if type(today) is not date:
            raise ValueError("Invalid analysis date")

        return tuple(
            self._classify_batch(
                product, batch, today, warning_days
            )
            for batch in batches
        )

    # retrieve expiry information for a specific batch identifier
    def get_batch_expiry(
        self, barcode, batch_id, warning_days = 3, as_of = None
    ):
        if (
            not isinstance(batch_id, str)
            or not re.fullmatch(
                r"[A-Za-z0-9][A-Za-z0-9_-]*", batch_id.strip()
            )
        ):
            raise ValueError("Invalid batch identifier")

        results = tuple(
            result
            for result in self.get_expiry_statuses(
                barcode, warning_days, as_of
            )
            if result.batch_id == batch_id.strip()
        )

        if not results:
            raise ValueError("Batch not found")

        return results