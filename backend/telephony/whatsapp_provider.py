from datetime import datetime
from typing import Any, Optional

import httpx

from config import settings
from config.logging import logger
from schemas.whatsapp import WhatsAppEvent


class WhatsAppProvider:

    provider_name = "whatsapp"

    async def validate_webhook(
        self,
        headers: dict[str, Any],
        payload: dict[str, Any],
    ) -> bool:
        return payload.get("object") == "whatsapp_business_account"

    async def parse_webhook(
        self,
        payload: dict[str, Any],
    ) -> Optional[WhatsAppEvent]:

        entry = payload["entry"][0]
        change = entry["changes"][0]
        value = change["value"]

        messages = value.get("messages")

        # Ignore status updates, delivery receipts, etc.
        if not messages:
            return None

        message = messages[0]

        sender = message["from"]

        return WhatsAppEvent(
            message_id=message["id"],
            phone_number_id=value["metadata"]["phone_number_id"],
            sender_number=sender,
            message_type=message["type"],
            text=message.get("text", {}).get("body"),
            media_id=message.get("audio", {}).get("id"),
            mime_type=message.get("audio", {}).get("mime_type"),
            timestamp=datetime.fromtimestamp(
                int(message["timestamp"])
            ),
        )

    async def download_media(
        self,
        media_id: str,
    ) -> bytes:

        headers = {
            "Authorization": f"Bearer {settings.whatsapp_access_token}"
        }

        try:

            async with httpx.AsyncClient(timeout=60) as client:

                # Step 1: Fetch media metadata
                response = await client.get(
                    f"https://graph.facebook.com/{settings.whatsapp_api_version}/{media_id}",
                    headers=headers,
                )

                response.raise_for_status()

                media_url = response.json()["url"]

                # Step 2: Download media
                response = await client.get(
                    media_url,
                    headers=headers,
                )

                response.raise_for_status()

                logger.info(
                    f"Downloaded WhatsApp media: {media_id}"
                )

                return response.content

        except httpx.HTTPStatusError as exc:

            logger.exception(
                f"WhatsApp media download failed: {exc.response.text}"
            )
            raise

        except Exception as exc:

            logger.exception(
                f"Unexpected error downloading media: {exc}"
            )
            raise

    async def send_text_message(
        self,
        to: str,
        message: str,
    ) -> dict:
        """
        Send a WhatsApp text message using the Meta Cloud API.
        """

        headers = {
            "Authorization": f"Bearer {settings.whatsapp_access_token}",
            "Content-Type": "application/json",
        }

        payload = {
            "messaging_product": "whatsapp",
            "recipient_type": "individual",
            "to": to,
            "type": "text",
            "text": {
                "preview_url": False,
                "body": message,
            },
        }

        try:

            async with httpx.AsyncClient(timeout=60) as client:

                response = await client.post(
                    f"https://graph.facebook.com/{settings.whatsapp_api_version}/{settings.whatsapp_phone_number_id}/messages",
                    headers=headers,
                    json=payload,
                )

                response.raise_for_status()

                logger.info(
                    f"WhatsApp message sent successfully to {to}"
                )

                return response.json()

        except httpx.HTTPStatusError as exc:

            logger.exception(
                f"WhatsApp API Error: {exc.response.text}"
            )
            raise

        except Exception as exc:

            logger.exception(
                f"Failed to send WhatsApp message: {exc}"
            )
            raise