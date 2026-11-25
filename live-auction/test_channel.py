import os
import django
import asyncio

os.environ.setdefault(
    "DJANGO_SETTINGS_MODULE",
    "config.settings"
)

django.setup()

from channels.layers import get_channel_layer


async def main():

    layer = get_channel_layer()

    print("Testing Redis channel layer...")

    await layer.send(
        "test_channel",
        {
            "type": "test.message",
            "message": "Hello Redis"
        }
    )

    print("Redis SEND successful")

    message = await asyncio.wait_for(
        layer.receive("test_channel"),
        timeout=5
    )

    print("Redis RECEIVE successful:", message)


asyncio.run(main())