# required imports

from fastapi import APIRouter, Depends, HTTPException, Query, Request
from sqlalchemy.orm import Session

from config import settings
from config.logging import logger
from database.session import get_db
from schemas.whatsapp_webhook import WhatsAppWebhookRequest
from services.whatsapp_service import WhatsAppService
from telephony.whatsapp_provider import WhatsAppProvider

router = APIRouter(
    prefix="/whatsapp",
    tags=["WhatsApp"],
)

provider = WhatsAppProvider()


@router.get("/webhook")
async def verify_webhook(
    hub_mode: str = Query(alias="hub.mode"),
    hub_verify_token: str = Query(alias="hub.verify_token"),
    hub_challenge: str = Query(alias="hub.challenge"),
):

    if (
        hub_mode == "subscribe"
        and hub_verify_token == settings.whatsapp_verify_token
    ):
        return int(hub_challenge)

    raise HTTPException(
        status_code=403,
        detail="Webhook verification failed.",
    )


@router.post("/webhook")
async def receive_webhook(
    payload: WhatsAppWebhookRequest,
    request: Request,
    db: Session = Depends(get_db),
):

    payload_dict = payload.model_dump()

    is_valid = await provider.validate_webhook(
        headers=dict(request.headers),
        payload=payload_dict,
    )

    if not is_valid:
        raise HTTPException(
            status_code=400,
            detail="Invalid WhatsApp webhook.",
        )

    event = await provider.parse_webhook(
        payload_dict
    )

    # Ignore delivery receipts, read receipts, status updates, etc.
    if event is None:

        logger.info(
            "Ignoring non-message WhatsApp webhook."
        )

        return {
            "success": True,
            "message": "Webhook ignored.",
        }

    result = await WhatsAppService.process_message(
        db=db,
        event=event,
    )

    logger.info(
        f"Processed WhatsApp {event.message_type} "
        f"from {event.sender_number}"
    )

    return {
        "success": True,
        "message": result,
    }