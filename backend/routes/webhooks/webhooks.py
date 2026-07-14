from fastapi import APIRouter, Body, Depends, Request, status

from schemas.common import SuccessResponse
from services.telephony_services import TelephonyService
from telephony.base import BaseTelephonyProvider
from telephony.exotel_client import ExotelProvider
from sqlalchemy.orm import Session
from database.session import get_db

router = APIRouter(
    prefix="/webhooks",
    tags=["Webhooks"],
)


def get_telephony_provider() -> BaseTelephonyProvider:
    return ExotelProvider()


@router.post(
    "/exotel/incoming-call",
    response_model=SuccessResponse,
    status_code=status.HTTP_200_OK,
)
async def incoming_call(
    request: Request,
    payload: dict = Body(...),
    db: Session = Depends(get_db),
    provider: BaseTelephonyProvider = Depends(get_telephony_provider),
):
    headers = dict(request.headers)

    await TelephonyService.process_incoming_call(
    db=db,
    provider=provider,
    headers=dict(request.headers),
    payload=payload,
)

    return SuccessResponse(
        success=True,
        message="Webhook processed successfully."
    )