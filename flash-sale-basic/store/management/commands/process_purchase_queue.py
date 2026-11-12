
import json
import logging
import random

from django.core.management.base import BaseCommand
from django.db import transaction

from store.models import Product
from config.redis_client import redis_client
from store.inventory import (reserve_stock,reserve_or_wait,release_and_promote,)


logger = logging.getLogger(__name__)

PAYMENT_SUCCESS_RATE = 0.90

def simulate_payment():
    """Return True for success and False for failure."""
    return random.random() < PAYMENT_SUCCESS_RATE

class Command(BaseCommand):
    help = "Process flash-sale purchase requests in FIFO queue order"

    def handle(self, *args, **options):
        self.stdout.write("FIFO purchase worker started")

        while True:
            # Wait until a purchase request is available.
            item = redis_client.blpop(
                "purchase_queue:all",
                timeout=0,
            )

            _, payload = item
            purchase = json.loads(payload)

            request_id = purchase["request_id"]
            product_id = purchase["product_id"]
            result_key = f"purchase_result:{request_id}"

            try:
                # Atomically reserve stock in Redis.
                result = reserve_stock(product_id)

                if result == "NOT_INITIALIZED":
                    self.save_result(
                        result_key,
                        purchase,
                        "RETRY",
                        "Inventory is not initialized",
                    )
                    continue

                if result == "SOLD_OUT":
                    self.save_result(
                        result_key,
                        purchase,
                        "REJECTED",
                        "Sold out",
                    )
                    continue

                # Persist the pending order in MySQL.
                # Adapt this section to your actual order model.
                with transaction.atomic():
                    product = Product.objects.select_for_update().get(
                        id=product_id
                    )

                    # TODO: Create your PendingOrder/Order record here.
                    # Include request_id as a unique idempotency key.
                    #
                    # IMPORTANT: Do not decrement product.stock here
                    # unless you also implement the Redis/MySQL
                    # consistency and recovery strategy.

                self.save_result(
                    result_key,
                    purchase,
                    "RESERVED",
                    "Inventory reserved",
                    remaining_stock=result,
                )

            except Exception:
                logger.exception(
                    "Failed to process purchase %s", request_id
                )

                # A production implementation must recover this request
                # safely before acknowledging it as completed.
                self.save_result(
                    result_key,
                    purchase,
                    "ERROR",
                    "Processing failed; reconciliation required",
                )

    def save_result(
        self,
        key,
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

        redis_client.set(key, json.dumps(result), ex=86400)
