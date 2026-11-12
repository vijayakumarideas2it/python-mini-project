from django.shortcuts import render

import time
import json
import uuid
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.db.models import F

from config.redis_client import redis_client
from .inventory import reserve_stock

from .models import Product
from .serializers import ProductSerializer

# Create your views here.
class ProductDetailView(APIView):

    def get(self, request, product_id):
        product = Product.objects.get(id = product_id)
        serializer = ProductSerializer(product)

        return Response(serializer.data)


class BuyProductView(APIView):

    def post(self, request):
        product_id = request.data.get("product_id")

        if not product_id:
            return Response(
                {
                    "success": False,
                    "message": "product_id is required"
                },
                status=status.HTTP_400_BAD_REQUEST
            )

        try:
            product = Product.objects.get(id = product_id)
        except Product.DoesNotExist:
            return Response(
                {
                    "success": False,
                    "message": "Product not found"
                },
                status=status.HTTP_400_BAD_REQUEST
            )

        if product.stock <= 0:
            return Response(
                {
                    "success": False,
                    "message": "Product sold out"
                },
                status=status.HTTP_400_BAD_REQUEST
            )

        # TEMPORARY DELAY
        # We are intentionally adding this
        # to make the race condition easier to reproduce.
        #time.sleep(0.1)

        # Reduce stock
        product.stock -= 1
        product.save()

        return Response(
            {
                "success": True,
                "message": "Purchase successful"
            },
            status=status.HTTP_200_OK
        )


class AtomicBuyProductView(APIView):

    def post(self, request):
        product_id = request.data.get("product_id")

        if not product_id:
            return Response(
                {
                    "success": False,
                    "message": "product_id is required"
                },
                status=status.HTTP_400_BAD_REQUEST
            )

        updated = Product.objects.filter(id=product_id, stock__gt=0).update(stock=F("stock") - 1)

        if updated == 0:

            if not Product.objects.filter(id=product_id).exists():
                return Response(
                    {
                        "success": False,
                        "message": "Product not found"
                    },
                    status=status.HTTP_404_NOT_FOUND
                )

            return Response(
                {
                    "success": False,
                    "message": "Product sold out"
                },
                status=status.HTTP_400_BAD_REQUEST
            )


        return Response(
            {
                "success": True,
                "message": "Purchase successful"
            },
            status=status.HTTP_200_OK
        )

class SetFlashSaleStockCountInRedisView(APIView):

    def post(self, request):
        product_id = request.data.get("product_id")
        product_count = request.data.get("available_count")

        if not product_id:
            return Response(
                {
                    "success": False,
                    "message": "product_id is required"
                },
                status=status.HTTP_400_BAD_REQUEST
            )

        try:
            product = Product.objects.get(id = product_id)
        except Product.DoesNotExist:
            return Response(
                {
                    "success": False,
                    "message": "Product not found"
                },
                status=status.HTTP_400_BAD_REQUEST
            )

        # Save product count in DB
        product.stock = product_count
        product.save()

        # Save product count in Redis
        stock_key = f"flashsale:product:{product_id}:stock"
        redis_client.set(stock_key, product_count)

        # Clear existing waiting queue for others
        queue_key = f"purchase_queue:waiting:{product_id}"
        redis_client.delete(queue_key)

        return Response(
            {
                "success": True,
                "message": "Product available count saved successful"
            },
            status=status.HTTP_200_OK
        )

class ReserveProductInRedisView(APIView):

    def post(self, request):
        product_id = request.data.get("product_id")

        if not product_id:
            return Response(
                {
                    "success": False,
                    "message": "product_id is required"
                },
                status=status.HTTP_400_BAD_REQUEST
            )

        try:
            product = Product.objects.get(id = product_id)
        except Product.DoesNotExist:
            return Response(
                {
                    "success": False,
                    "message": "Product not found"
                },
                status=status.HTTP_400_BAD_REQUEST
            )

        # Step 1: Reserve inventory atomically in Redis.
        result = reserve_stock(product_id)

        if result == "NOT_INITIALIZED":
            return Response(
                {"error": "Inventory is not initialized"},
                status=status.HTTP_503_SERVICE_UNAVAILABLE,
            )

        if result == "SOLD_OUT":
            return Response(
                {"error": "Sold out"},
                status=status.HTTP_409_CONFLICT,
            )

        # Step 2: Create a pending order in MySQL.

        return Response(
            {
                "message": "Inventory reserved",
                "remaining_stock": result,
                "status": "RESERVED",
            },
            status=status.HTTP_201_CREATED,
        )

class FIFOReserveProductInRedisView(APIView):

    def post(self, request):
        product_id = request.data.get("product_id")
        user_id = request.data.get("user_id")

        if not product_id or not user_id:
            return Response(
                {
                    "success": False,
                    "message": "product_id and user_id are required",
                },
                status=status.HTTP_400_BAD_REQUEST,
            )

        try:
            Product.objects.get(id=product_id)
        except Product.DoesNotExist:
            return Response(
                {"success": False, "message": "Product not found"},
                status=status.HTTP_400_BAD_REQUEST,
            )

        request_id = str(uuid.uuid4())

        purchase = {
            "request_id": request_id,
            "product_id": int(product_id),
            "user_id": int(user_id),
        }

        queue_key = "purchase_queue:all"
        result_key = f"purchase_result:{request_id}"

        # Record the initial state and enqueue atomically.
        with redis_client.pipeline(transaction=True) as pipe:
            pipe.set(
                result_key,
                json.dumps({
                    **purchase,
                    "status": "QUEUED",
                }),
                ex=86400,
            )
            pipe.rpush(queue_key, json.dumps(purchase))
            pipe.execute()

        return Response(
            {
                "success": True,
                "message": "Purchase request queued",
                "request_id": request_id,
                "status": "QUEUED",
            },
            status=status.HTTP_202_ACCEPTED,
        )

class PurchaseResultView(APIView):

    def get(self, request, request_id):
        result_key = f"purchase_result:{request_id}"
        result = redis_client.get(result_key)

        if result is None:
            return Response(
                {
                    "message": "Purchase result not found or expired"
                },
                status=status.HTTP_404_NOT_FOUND,
            )

        return Response(json.loads(result))
