
from channels.generic.websocket import AsyncWebsocketConsumer


class EchoConsumer(AsyncWebsocketConsumer):

    async def connect(self):

        print("WebSocket client connected")

        await self.accept()

        await self.send(
            text_data="Connected to Live Auction Server"
        )

    async def receive(self, text_data=None, bytes_data=None):

        print(f"Received message: {text_data}")

        await self.send(
            text_data=f"Server received: {text_data}"
        )

    async def disconnect(self, close_code):

        print("WebSocket client disconnected")
