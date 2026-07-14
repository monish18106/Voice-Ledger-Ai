from sqlalchemy.orm import Session

from config.logging import logger

from models.communication_history import CommunicationHistory
from models.enums import (
    AIProcessingStatus,
    CommunicationSource,
)


class CommunicationService:

    @classmethod
    async def create_entry(
        cls,
        db: Session,
        source: CommunicationSource,
        transcript: str,
        customer_name: str | None = None,
        phone_number: str | None = None,
        ai_status: AIProcessingStatus = AIProcessingStatus.PROCESSING,
        ai_response: dict | None = None,
        order_id=None,
    ):

        communication = CommunicationHistory(

            source=source,

            phone_number=phone_number,

            customer_name=customer_name,

            transcript=transcript,

            ai_status=ai_status,

            ai_response=ai_response,

            order_id=order_id,

        )

        db.add(communication)

        db.flush()

        db.refresh(communication)

        logger.info(
            f"Communication stored: {communication.id}"
        )

        return communication
    @classmethod
    async def update_success(
        cls,
        db: Session,
        communication: CommunicationHistory,
        ai_response: dict,
        order_id,
    ):

        communication.ai_status = AIProcessingStatus.SUCCESS

        communication.ai_response = ai_response

        communication.order_id = order_id

        db.commit()

        db.refresh(communication)

        return communication


    @classmethod
    async def update_failed(
        cls,
        db: Session,
        communication: CommunicationHistory,
        ai_response: dict | None = None,
    ):

        communication.ai_status = AIProcessingStatus.FAILED

        communication.ai_response = ai_response

        db.commit()

        db.refresh(communication)

        return communication