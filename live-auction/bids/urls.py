from django.urls import path

from .views import (
    PlaceBidView,
    BidHistoryView
)

urlpatterns = [

    path(
        'auctions/<int:auction_id>/place/',
        PlaceBidView.as_view(),
        name='place-bid'
    ),

    path(
        'auctions/<int:auction_id>/history/',
        BidHistoryView.as_view(),
        name='bid-history'
    ),
]