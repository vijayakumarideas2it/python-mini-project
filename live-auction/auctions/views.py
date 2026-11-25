from rest_framework import generics
from rest_framework.permissions import IsAuthenticated

from .models import Auction
from .serializers import AuctionSerializer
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