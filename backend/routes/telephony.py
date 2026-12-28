# required imports

from fastapi import APIRouter, Depends, Request
from sqlalchemy.orm import Session

from database.session import get_db
from schemas.call import ExotelWebhookRequest
from services.telephony_services import TelephonyService
from telephony.telephony_provider import ExotelProvider

router = APIRouter(
    prefix="/telephony",
    tags=["Telephony"],
)


@router.post("/exotel/webhook")
async def exotel_webhook(
    payload: ExotelWebhookRequest,
    request: Request,
    db: Session = Depends(get_db),
):
    provider = ExotelProvider()

    call_event = await TelephonyService.process_incoming_call(
        db=db,
        provider=provider,
        headers=dict(request.headers),
        payload=payload.model_dump(by_alias=True),
    )

    return {
        "success": True,
        "message": "Webhook processed successfully.",
        "provider_call_id": call_event.provider_call_id,
        "status": call_event.status,
    }