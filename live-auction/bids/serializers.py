
from rest_framework import serializers
from .models import Bid


class BidCreateSerializer(serializers.ModelSerializer):

    class Meta:
        model = Bid
        fields = ['id', 'auction', 'bid_amount']

    def validate_bid_amount(self, value):

        if value <= 0:
            raise serializers.ValidationError(
                "Bid amount must be greater than zero."
            )

        return value


class BidSerializer(serializers.ModelSerializer):

    username = serializers.ReadOnlyField(
        source='user.username'
    )

    class Meta:
        model = Bid
        fields = [
            'id',
            'auction',
            'username',
            'bid_amount',
            'created_at',
        ]
