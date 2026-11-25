
from django.db import transaction
from django.utils import timezone
from rest_framework.exceptions import ValidationError

from auctions.models import Auction
from .models import Bid


@transaction.atomic
def place_bid(*, auction_id, user, bid_amount):

    # Lock the auction row
    auction = Auction.objects.select_for_update().get(
        id=auction_id
    )

    # Check auction ownership
    if auction.created_by_id == user.id:
        raise ValidationError(
            "You cannot bid on your own auction."
        )

    # Check auction status
    if auction.status != Auction.Status.LIVE:
        raise ValidationError(
            "This auction is not live."
        )

    # Check auction time
    now = timezone.now()

    if now < auction.start_time:
        raise ValidationError(
            "Auction has not started yet."
        )

    if now >= auction.end_time:
        raise ValidationError(
            "Auction has already ended."
        )

    # Check bid amount
    if bid_amount <= auction.current_price:
        raise ValidationError(
            f"Bid must be greater than {auction.current_price}."
        )

    # Save bid
    bid = Bid.objects.create(
        auction=auction,
        user=user,
        bid_amount=bid_amount
    )

    # Update auction price
    auction.current_price = bid_amount

    auction.save(update_fields=['current_price', 'updated_at'])

    return bid
