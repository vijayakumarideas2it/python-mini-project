from rest_framework import serializers
from django.contrib.auth import get_user_model
from restaurants.models import RestaurantDocument, Restaurant

User = get_user_model()


class RestaurantSerializer(serializers.ModelSerializer):

    manager = serializers.PrimaryKeyRelatedField(
        queryset=User.objects.filter(
            role="RESTAURANT_MANAGER"
        )
    )

    class Meta:
        model = Restaurant
        fields = "__all__"

class RestaurantDocumentSerializer(serializers.ModelSerializer):

    class Meta:
        model = RestaurantDocument
        fields = "__all__"