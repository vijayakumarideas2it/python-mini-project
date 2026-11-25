
from rest_framework import serializers
from accounts.models import User


class RegisterSerializer(serializers.ModelSerializer):

    password = serializers.CharField(
        write_only=True,
        min_length=8
    )

    class Meta:
        model = User
        fields = [
            'username',
            'email',
            'password',
            'first_name',
            'last_name',
            'phone_number'
        ]

class StaffCreateSerializer(serializers.ModelSerializer):

    password = serializers.CharField(
        write_only=True,
        min_length=8
    )

    class Meta:
        model = User
        fields = [
            'username',
            'email',
            'password',
            'first_name',
            'last_name',
            'phone_number',
            'role'
        ]

    def validate_role(self, value):
        allowed_roles = [
            User.Role.RESTAURANT_MANAGER,
            User.Role.DELIVERY_AGENT
        ]

        if value not in allowed_roles:
            raise serializers.ValidationError(
                "Only Restaurant Manager and Delivery Agent roles are allowed."
            )

        return value

