from django.db import models
from members.models import Member

# Create your models here.
class Author(models.Model):
    name = models.CharField(max_length=40)
    email = models.EmailField(unique=True)

    def __str__(self):
        return self.name

class Category(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name

class Book(models.Model):
    title = models.CharField(max_length=200)
    isbn = models.CharField(max_length=20, unique=True)
    published_date = models.DateField(null=True, blank=True)

    author = models.ForeignKey(Author, on_delete=models.CASCADE)

    category = models.ForeignKey(Category, on_delete=models.CASCADE)

    available_copies = models.PositiveIntegerField(default=0)

    def __str__(self):
        return self.title

class BorrowRecord(models.Model):

    class BorrowedStatus(models.TextChoices):
        BORROWED = "BORROWED", "Borrowed"
        RETURNED = "RETURNED", "Returned"
        OVER_DUE = "OVER_DUE", "Over Due"


    book = models.ForeignKey(Book, on_delete=models.CASCADE)
    member = models.ForeignKey(Member, on_delete=models.CASCADE)
    status = models.CharField(max_length=30, choices=BorrowedStatus.choices,default=BorrowedStatus.BORROWED)
    borrowed_date = models.DateField(auto_now_add=True)
    returned_date = models.DateField(null=True, blank=True)

