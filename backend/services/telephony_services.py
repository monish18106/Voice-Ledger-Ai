from typing import Any

from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from database.crud_calls import CallCRUD
from schemas.telephony import CallEvent
from telephony.base import BaseTelephonyProvider


class TelephonyService:
    """
    Service layer for processing telephony events.
    """

    @staticmethod
    async def process_incoming_call(
        db: Session,
        provider: BaseTelephonyProvider,
        headers: dict[str, Any],
        payload: dict[str, Any],
    ) -> CallEvent:

        is_valid = await provider.validate_webhook(
            headers=headers,
            payload=payload,
        )

        if not is_valid:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Invalid webhook payload.",
            )

        call_event = await provider.parse_webhook(payload)

        existing_call = CallCRUD.get_by_provider_call_id(
            db=db,
            provider_name=call_event.provider_name,
            provider_call_id=call_event.provider_call_id,
        )

        if existing_call:
            return call_event

        CallCRUD.create_call(
            db=db,
            event=call_event,
        )

        return call_event