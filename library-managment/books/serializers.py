from rest_framework import serializers

from .models import Author, Category, Book, BorrowRecord

class AuthorSerializer(serializers.ModelSerializer):

    class Meta:
        model = Author

        fields = [
            "id",
            "name",
            "email"
        ]

        read_only_fields = [
            "id",
        ]

class CategorySerializer(serializers.ModelSerializer):

    class Meta:
        model = Category

        fields = [
            "id",
            "name"
        ]

        read_only_fields = [
            "id"
        ]

class BookSerializer(serializers.ModelSerializer):

    author_detail = AuthorSerializer(source="author",read_only=True)
    category_detail = CategorySerializer(source="category",read_only=True)

    class Meta:
        model = Book

        fields = [
            "id",
            "title",
            "isbn",
            "published_date",
            "available_copies",
            "author",
            "author_detail",
            "category",
            "category_detail",
        ]

        read_only = [
            "id",
            "author_detail",
            "category_detail",
        ]

class BorrowSerializer(serializers.ModelSerializer):

    class Meta:
        model = BorrowRecord

        fields = [
            "id",
            "status",
            "book",
            "member",
            "borrowed_date",
            "returned_date",
        ]

        read_only_fields = [
            "id",
            "status",
            "borrowed_date",
            "returned_date",
        ]

    def validate(self, data):
        member = data["member"]
        book = data["book"]

        if book.available_copies <= 0:
            raise serializers.ValidationError(
                "No copies of this book are currently available."
            )

        already_borrowed = BorrowRecord.objects.filter(
            member = member,
            book = book,
            status = BorrowRecord.BorrowedStatus.BORROWED
        ).exists()

        if already_borrowed:
            raise serializers.ValidationError(
                "This member has already borrowed this book."
            )

        return data
