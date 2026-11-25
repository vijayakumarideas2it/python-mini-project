from channels.db import database_sync_to_async
from .services import place_bid


@database_sync_to_async
def async_place_bid(*, auction_id, user, bid_amount):
    return place_bid(
        auction_id=auction_id,
        user=user,
        bid_amount=bid_amount
    )