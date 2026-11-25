from django.urls import path

from .views import (
    AuctionCreateView,
    AuctionListView,
    AuctionDetailView,
)

urlpatterns = [

    path(
        '',
        AuctionListView.as_view(),
        name='auction-list'
    ),

    path(
        'create/',
        AuctionCreateView.as_view(),
        name='auction-create'
    ),

    path(
        '<int:pk>/',
        AuctionDetailView.as_view(),
        name='auction-detail'
    ),
]