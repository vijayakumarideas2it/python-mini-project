import json

from bids.async_services import async_place_bid
from rest_framework.exceptions import ValidationError
from channels.generic.websocket import AsyncWebsocketConsumer


class AuctionRoomConsumer(AsyncWebsocketConsumer):

    async def send_json_error(self, message):
        await self.send(
            text_data=json.dumps({
                "type": "error",
                "message": message
            })
        )

    async def auction_bid_placed(self, event):
        await self.send(
            text_data=json.dumps({
                "type": "bid_placed",
                "bid": event["bid"]
            })
        )

    async def connect(self):
        user = self.scope["user"]

        print("Connected user:", user)
        print("Authenticated:", user.is_authenticated)

        # Get auction ID from WebSocket URL
        self.auction_id = self.scope["url_route"]["kwargs"]["auction_id"]

        # Create group name
        self.group_name = f"auction_{self.auction_id}"

        # Add this WebSocket connection to the group
        await self.channel_layer.group_add(
            self.group_name,
            self.channel_name
        )

        await self.accept()

        await self.send(
            text_data=f"Joined auction room {self.auction_id}"
        )

    async def receive(self, text_data=None, bytes_data=None):

        if self.scope["user"].role != "BIDDER":
            raise ValueError("Only bidders can place bids")

        try:
            data = json.loads(text_data)

            action = data.get("action")

            if action == "place_bid":

                bid_amount = data.get("bid_amount")

                if bid_amount is None:
                    raise ValueError("bid_amount is required")

                bid = await async_place_bid(
                    auction_id=self.auction_id,
                    user=self.scope["user"],
                    bid_amount=bid_amount
                )

                # Broadcast only after successful database transaction
                await self.channel_layer.group_send(
                    self.group_name,
                    {
                        "type": "auction.bid_placed",
                        "bid": {
                            "id": bid.id,
                            "username": bid.user.username,
                            "bid_amount": str(bid.bid_amount),
                            "created_at": bid.created_at.isoformat()
                        }
                    }
                )

            else:
                raise ValueError("Unsupported action")

        except ValidationError as exc:
            await self.send_json_error(str(exc.detail))

        except (ValueError, TypeError, json.JSONDecodeError) as exc:
            await self.send_json_error(str(exc))

        except Exception:
            await self.send_json_error("Unable to place bid. Please try again.")

    async def auction_message(self, event):

        # Receive the group event and send it to WebSocket client
        await self.send(
            text_data=event["message"]
        )

    async def disconnect(self, close_code):

        # Remove connection from group
        await self.channel_layer.group_discard(
            self.group_name,
            self.channel_name
        )



#
# from channels.generic.websocket import AsyncWebsocketConsumer
#
#
# class EchoConsumer(AsyncWebsocketConsumer):
#
#     async def connect(self):
#
#         print("WebSocket client connected")
#
#         await self.accept()
#
#         await self.send(
#             text_data="Connected to Live Auction Server"
#         )
#
#     async def receive(self, text_data=None, bytes_data=None):
#
#         print(f"Received message: {text_data}")
#
#         await self.send(
#             text_data=f"Server received: {text_data}"
#         )
#
#     async def disconnect(self, close_code):
#
#         print("WebSocket client disconnected")
