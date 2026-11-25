
from django.db import transaction

from auctions.models import Auction
from bids.models import Bid
from rest_framework.exceptions import ValidationError


@transaction.atomic
def complete_auction(*, auction_id, user):

    auction = Auction.objects.select_for_update().get(
        id=auction_id
    )

    # Only the auction creator can complete it
    if auction.created_by_id != user.id:
        raise ValidationError(
            "Only the auctioneer who created this auction can complete it."
        )

    if auction.status != Auction.Status.LIVE:
        raise ValidationError(
            "Only live auctions can be completed."
        )

    # Find the highest accepted bid
    highest_bid = (
        Bid.objects
        .filter(auction=auction)
        .select_related("user")
        .order_by("-bid_amount", "created_at", "id")
        .first()
    )

    auction.winner = highest_bid.user if highest_bid else None
    auction.status = Auction.Status.COMPLETED

    auction.save(
        update_fields=["winner", "status", "updated_at"]
    )

    return auction, highest_bid
