
import os
import asyncio
import django

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
django.setup()

from channels.layers import get_channel_layer


async def test_channel_layer():
    layer = get_channel_layer()

    print("Channel layer:", layer)

    await layer.send(
        "test_channel",
        {
            "type": "test.message",
            "text": "Hello Redis"
        }
    )

    message = await layer.receive("test_channel")

    print("Received:", message)


asyncio.run(test_channel_layer())
