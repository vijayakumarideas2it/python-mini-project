from logging import raiseExceptions

from django.shortcuts import render
from rest_framework.viewsets import ModelViewSet
from rest_framework import status
from django.db import transaction
from rest_framework.response import Response
from django.utils import timezone
from rest_framework.decorators import action

from .models import Author, Category, Book, BorrowRecord
from .serializers import AuthorSerializer, CategorySerializer, BookSerializer, BorrowSerializer

# Create your views here.
class AuthorViewSet(ModelViewSet):

    serializer_class = AuthorSerializer

    def get_queryset(self):
        return Author.objects.all()

class CategoryViewSet(ModelViewSet):

    serializer_class = CategorySerializer

    def get_queryset(self):
        return Category.objects.all()

class BookViewSet(ModelViewSet):

    serializer_class = BookSerializer

    def get_queryset(self):
        return Book.objects.all()


class BorrowViewSet(ModelViewSet):

    serializer_class = BorrowSerializer
    queryset = BorrowRecord.objects.all()

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        with transaction.atomic():
            book = Book.objects.select_for_update().get(
                id = serializer.validated_data["book"].id
            )

            if book.available_copies <= 0:
                return Response({
                    "message": "No copies available."
                }, status=status.HTTP_400_BAD_REQUEST)

            borrow_record = serializer.save()

            book.available_copies -= 1
            book.save(update_fields=["available_copies"])

            return Response(
                {
                    "message": "Book borrowed successfully.",
                    "borrow_id": borrow_record.id,
                    "book": book.title,
                    "available_copies": book.available_copies
                },
                status=status.HTTP_201_CREATED
            )

    @action(detail=True, methods=["post"], url_path="return")
    def return_book(self, request, pk=None):

        with transaction.atomic():
            borrow_record = (
                BorrowRecord.objects
                .select_for_update()
                .select_related("book")
                .get(pk=pk)
            )

            if borrow_record.status != BorrowRecord.BorrowedStatus.BORROWED:
                return Response(
                    {
                        "message": "This book has already been returned."
                    },
                    status=status.HTTP_400_BAD_REQUEST
                )

            book = Book.objects.select_for_update().get(
                pk=borrow_record.book_id
            )

            borrow_record.status = (
                BorrowRecord.BorrowedStatus.RETURNED
            )

            borrow_record.returned_date = timezone.now()

            borrow_record.save(
                update_fields=[
                    "status",
                    "returned_date"
                ]
            )

            book.available_copies += 1

            book.save(
                update_fields=["available_copies"]
            )

        return Response(
            {
                "message": "Book returned successfully.",
                "book": book.title,
                "available_copies": book.available_copies
            },
            status=status.HTTP_200_OK
        )


