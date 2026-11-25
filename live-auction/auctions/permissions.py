from rest_framework.permissions import BasePermission
from accounts.models import User


class IsAuctioneer(BasePermission):

    message = "Only auctioneers can create auctions."

    def has_permission(self, request, view):

        return (
            request.user.is_authenticated
            and request.user.role == User.Role.AUCTIONEER
        )