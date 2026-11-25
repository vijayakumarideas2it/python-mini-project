from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

from .serializers import (
    BidCreateSerializer,
    BidSerializer
)

from .services import place_bid
from .models import Bid


class PlaceBidView(generics.GenericAPIView):

    serializer_class = BidCreateSerializer
    permission_classes = [IsAuthenticated]

    def post(self, request, auction_id):

        serializer = self.get_serializer(
            data={
                **request.data,
                'auction': auction_id
            }
        )

        serializer.is_valid(raise_exception=True)

        bid = place_bid(
            auction_id=auction_id,
            user=request.user,
            bid_amount=serializer.validated_data['bid_amount']
        )

        return Response(
            BidSerializer(bid).data,
            status=201
        )

class BidHistoryView(generics.ListAPIView):

    serializer_class = BidSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):

        return Bid.objects.filter(
            auction_id=self.kwargs['auction_id']
        ).select_related('user', 'auction')