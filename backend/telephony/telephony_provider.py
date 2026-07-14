from datetime import datetime
from typing import Any

from models.enums import CallStatus
from schemas.telephony import CallEvent
from telephony.base import BaseTelephonyProvider


class ExotelProvider(BaseTelephonyProvider):
    """
    Exotel telephony provider.
    """

    provider_name = "exotel"

    async def validate_webhook(
        self,
        headers: dict[str, Any],
        payload: dict[str, Any],
    ) -> bool:
        """
        MVP implementation.

        For now we only verify that the required
        fields exist.

        Later we'll validate Exotel signatures.
        """

        required_fields = (
            "CallSid",
            "From",
            "To",
            "CallStatus",
        )

        return all(field in payload for field in required_fields)

    async def parse_webhook(
        self,
        payload: dict[str, Any],
    ) -> CallEvent:

        status_mapping = {
            "initiated": CallStatus.INITIATED,
            "ringing": CallStatus.RINGING,
            "answered": CallStatus.ANSWERED,
            "completed": CallStatus.COMPLETED,
            "missed": CallStatus.MISSED,
            "failed": CallStatus.FAILED,
        }

        call_status = status_mapping.get(
            payload.get("CallStatus", "").lower(),
            CallStatus.FAILED,
        )

        return CallEvent(
            provider_name=self.provider_name,
            provider_call_id=payload["CallSid"],
            caller_number=payload["From"],
            receiver_number=payload["To"],
            status=call_status,
            recording_url=payload.get("RecordingUrl"),
            started_at=self._parse_datetime(
                payload.get("StartTime")
            ),
            ended_at=self._parse_datetime(
                payload.get("EndTime")
            ),
            duration=self._parse_duration(
                payload.get("Duration")
            ),
        )

    @staticmethod
    def _parse_datetime(value: str | None):

        if not value:
            return None

        try:
            return datetime.fromisoformat(value)
        except Exception:
            return None

    @staticmethod
    def _parse_duration(value: Any):

        if value is None:
            return None

        try:
            return int(value)
        except Exception:
            return None