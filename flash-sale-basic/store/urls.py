from django.urls import path

from .views import ProductDetailView, BuyProductView, AtomicBuyProductView, SetFlashSaleStockCountInRedisView, ReserveProductInRedisView, FIFOReserveProductInRedisView, PurchaseResultView


urlpatterns = [
    path(
        "products/<int:product_id>/",
        ProductDetailView.as_view()
    ),
    path(
        "buy/",
        BuyProductView.as_view()
    ),
    path(
        "atomic-buy/",
        AtomicBuyProductView.as_view()
    ),
    path(
        "set-flash-sale-stock-count/",
        SetFlashSaleStockCountInRedisView.as_view()
    ),
    path(
        "reserve-product-in-redis/",
         ReserveProductInRedisView.as_view()
    ),
    path(
        "fifo-reserve-product-in-redis/",
         FIFOReserveProductInRedisView.as_view()
    ),
    path(
         "purchase-result/<str:request_id>/",
        PurchaseResultView.as_view(),
        name="purchase-result",
    ),
]