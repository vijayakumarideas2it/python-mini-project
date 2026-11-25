from django.urls import path
from .views import (
    RestaurantDocumentUploadView,
    RestaurantDocumentDownloadView,
    RestaurantCreateView
)

urlpatterns = [
    path(
        "",
        RestaurantCreateView.as_view(),
        name="restaurant-create"
    ),
    path(
        "documents/upload/",
        RestaurantDocumentUploadView.as_view(),
        name="document-upload"
    ),

    path(
        "documents/<int:document_id>/download/",
        RestaurantDocumentDownloadView.as_view(),
        name="document-download"
    ),
]