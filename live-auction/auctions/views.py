from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from .models import Auction
from .serializers import AuctionSerializer
from .services import complete_auction
from .permissions import IsAuctioneer


class AuctionCreateView(generics.CreateAPIView):

    queryset = Auction.objects.all()
    serializer_class = AuctionSerializer

    permission_classes = [
        IsAuthenticated,
        IsAuctioneer,
    ]

    def perform_create(self, serializer):

        serializer.save(
            created_by=self.request.user,
            current_price=serializer.validated_data['starting_price']
        )


class AuctionListView(generics.ListAPIView):

    queryset = Auction.objects.all()
    serializer_class = AuctionSerializer
    permission_classes = [IsAuthenticated]


class AuctionDetailView(generics.RetrieveAPIView):

    queryset = Auction.objects.all()
    serializer_class = AuctionSerializer
    permission_classes = [IsAuthenticated]

class AuctionCompleteView(APIView):

    permission_classes = [IsAuthenticated, IsAuctioneer]

    def post(self, request, pk):

        auction, highest_bid = complete_auction(
            auction_id=pk,
            user=request.user
        )

        return Response({
            "message": "Auction completed successfully",
            "auction_id": auction.id,
            "status": auction.status,
            "winner": (
                highest_bid.user.username
                if highest_bid else None
            ),
            "final_price": (
                str(highest_bid.bid_amount)
                if highest_bid else str(auction.starting_price)
            )
        }, status=status.HTTP_200_OK)