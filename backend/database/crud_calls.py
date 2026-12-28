# required imports

from sqlalchemy import select
from sqlalchemy.orm import Session

from models.call import Call
from schemas.telephony import CallEvent


class CallCRUD:

    @staticmethod
    def get_by_provider_call_id(
        db: Session,
        provider_name: str,
        provider_call_id: str,
    ) -> Call | None:

        result = db.execute(
            select(Call).where(
                Call.provider_name == provider_name,
                Call.provider_call_id == provider_call_id,
            )
        )

        return result.scalar_one_or_none()

    @staticmethod
    def create_call(
        db: Session,
        event: CallEvent,
    ) -> Call:

        call = Call(
            provider_name=event.provider_name,
            provider_call_id=event.provider_call_id,
            caller_number=event.caller_number,
            receiver_number=event.receiver_number,
            recording_url=event.recording_url,
            transcript=None,
            call_status=event.status,
            start_time=event.started_at,
            end_time=event.ended_at,
            duration_seconds=event.duration,
            customer_id=event.customer_id,
        )

        db.add(call)

        db.commit()

        db.refresh(call)

        return call