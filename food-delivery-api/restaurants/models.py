
from django.db import models
from django.conf import settings


class Restaurant(models.Model):

    name = models.CharField(max_length=255)
    description = models.TextField(blank=True)

    manager = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="managed_restaurants"
    )

    address = models.TextField()
    phone_number = models.CharField(max_length=15)

    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

class RestaurantDocument(models.Model):
    restaurant = models.ForeignKey(
        Restaurant,
        on_delete=models.CASCADE
    )

    document = models.FileField(
        upload_to="restaurant_documents/"
    )

    uploaded_at = models.DateTimeField(auto_now_add=True)

