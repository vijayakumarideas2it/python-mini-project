from rest_framework import serializers
from .models import Auction


class AuctionSerializer(serializers.ModelSerializer):

    created_by = serializers.ReadOnlyField(
        source='created_by.username'
    )

    class Meta:
        model = Auction
        fields = [
            'id',
            'title',
            'description',
            'starting_price',
            'current_price',
            'start_time',
            'end_time',
            'status',
            'created_by',
            'created_at',
        ]

        read_only_fields = [
            'current_price',
            'status',
            'created_by',
            'created_at',
        ]

    def validate(self, attrs):

        if attrs['end_time'] <= attrs['start_time']:
            raise serializers.ValidationError({
                'end_time': 'End time must be after start time.'
            })

        if attrs['starting_price'] <= 0:
            raise serializers.ValidationError({
                'starting_price': 'Starting price must be greater than zero.'
            })

        return attrs