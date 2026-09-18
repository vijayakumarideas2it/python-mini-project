from rest_framework.routers import DefaultRouter

from .views import AuthorViewSet, CategoryViewSet, BookViewSet, BorrowViewSet

router = DefaultRouter()

router.register(
    "authors",
    AuthorViewSet,
    basename="author"
)

router.register(
    "categories",
    CategoryViewSet,
    basename="category"
)

router.register(
    "books",
    BookViewSet,
    basename="book"
)

router.register(
    "borrow",
    BorrowViewSet,
    basename="borrow"
)

urlpatterns = router.urls