from django.db import models

class Warehouse(models.Model):
    name = models.CharField(max_length=100)
    address = models.TextField()
    latitude = models.FloatField()
    longitude = models.FloatField()

    def __str__(self):
        return self.name

class Vehicle(models.Model):
    vehicle_number = models.CharField(
        max_length=20,
        unique=True
    )
    capacity_kg = models.FloatField()
    is_available = models.BooleanField(default=True)

    def __str__(self):
        return self.vehicle_number

class Delivery(models.Model):

    class Priority(models.TextChoices):
        HIGH = "HIGH", "High"
        NORMAL = "NORMAL", "Normal"
        LOW = "LOW", "Low"

    class Status(models.TextChoices):
        PENDING = "PENDING", "Pending"
        ASSIGNED = "ASSIGNED", "Assigned"
        DELIVERED = "DELIVERED", "Delivered"

    customer_name = models.CharField(max_length=100)
    address = models.TextField()
    latitude = models.FloatField()
    longitude = models.FloatField()

    package_weight = models.FloatField()

    priority = models.CharField(
        max_length=10,
        choices=Priority.choices,
        default=Priority.NORMAL
    )

    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.PENDING
    )

    def __str__(self):
        return self.customer_name

