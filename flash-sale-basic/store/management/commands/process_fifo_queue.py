
import json
import logging
import random

from django.core.management.base import BaseCommand
from store.models import Product

from config.redis_client import redis_client
from store.inventory import (
    reserve_or_wait,
    release_and_promote,
)

logger = logging.getLogger(__name__)

PAYMENT_SUCCESS_RATE = 0.80


def simulate_payment():
    """Return True for success and False for failure."""
    return random.random() < PAYMENT_SUCCESS_RATE


class Command(BaseCommand):
    help = "Process flash-sale purchases in FIFO order"

    def handle(self, *args, **options):
        self.stdout.write("FIFO purchase worker started")

        while True:
            item = redis_client.blpop(
                "purchase_queue:all",
                timeout=0,
            )

            if not item:
                continue

            _, payload = item
            purchase = json.loads(payload)

            try:
                self.process_purchase(purchase)
            except Exception:
                logger.exception(
                    "Failed to process request %s",
                    purchase.get("request_id"),
                )

                self.save_result(
                    purchase,
                    "ERROR",
                    "Processing failed; manual reconciliation "
                    "may be required",
                )

    def process_purchase(self, purchase):
        request_id = purchase["request_id"]
        product_id = purchase["product_id"]

        # Validate the product before decrementing Redis stock.
        if not Product.objects.filter(id=product_id).exists():
            self.save_result(
                purchase,
                "REJECTED",
                "Product not found",
            )
            return

        reservation_status, remaining_stock = reserve_or_wait(
            product_id,
            purchase,
        )

        if reservation_status == "NOT_INITIALIZED":
            self.save_result(
                purchase,
                "RETRY",
                "Inventory is not initialized",
            )
            return

        if reservation_status == "WAITLISTED":
            self.save_result(
                purchase,
                "WAITLISTED",
                "Waiting for inventory",
            )
            return

        self.settle_payment(purchase, remaining_stock)

    def settle_payment(self, purchase, remaining_stock):
        """
        Process payments for reserved users.

        If a payment fails, recycle the reservation and continue
        with the next waiting user without re-reserving the stock.
        """
        while True:
            self.save_result(
                purchase,
                "PAYMENT_PROCESSING",
                "Simulating payment",
                remaining_stock,
            )

            if simulate_payment():
                self.save_result(
                    purchase,
                    "PAID",
                    "Payment successful; order confirmed",
                    remaining_stock,
                )
                return

            request_id = purchase["request_id"]
            product_id = purchase["product_id"]

            self.save_result(
                purchase,
                "PAYMENT_FAILED",
                "Payment failed; releasing reservation",
                remaining_stock,
            )

            release_status, next_purchase, stock = (
                release_and_promote(product_id, request_id)
            )

            if release_status == "RELEASED":
                logger.info(
                    "Released inventory for failed request %s",
                    request_id,
                )
                return

            if release_status == "PROMOTED":
                logger.info(
                    "Promoted request %s after payment failure %s",
                    next_purchase["request_id"],
                    request_id,
                )

                # The Lua script has already reserved the item
                # for this user. Do NOT decrement stock again.
                purchase = next_purchase
                remaining_stock = stock
                continue

            logger.error(
                "Could not recycle reservation for %s: %s",
                request_id,
                release_status,
            )
            return

    def save_result(
        self,
        purchase,
        state,
        message,
        remaining_stock=None,
    ):
        result = {
            **purchase,
            "status": state,
            "message": message,
        }

        if remaining_stock is not None:
            result["remaining_stock"] = remaining_stock

        result_key = (
            f"purchase_result:{purchase['request_id']}"
        )

        redis_client.set(
            result_key,
            json.dumps(result),
            ex=86400,
        )
