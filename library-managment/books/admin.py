from django.contrib import admin
from .models import Author, Category, Book

# Register your models here.
@admin.register(Author)
class AuthorAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "name",
        "email"
    )

    search_fields = (
        "name",
        "email"
    )

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "name",
    )
    search_fields = (
        "name",
    )

@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "title",
        "isbn",
        "published_date",
        "author",
        "category",
    )

    list_filter = (
        "author",
        "category"
    )

    search_fields = (
        "title",
        "isbn",
        "author__name",
        "category__name",
    )

