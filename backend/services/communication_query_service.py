from sqlalchemy.orm import Session

from models.communication_history import CommunicationHistory


class CommunicationQueryService:

    @classmethod
    async def get_all(
        cls,
        db: Session,
    ):

        rows = (

            db.query(CommunicationHistory)

            .order_by(
                CommunicationHistory.created_at.desc()
            )

            .all()

        )

        return [

            {

                "id": row.id,

                "source": row.source.value,

                "phone_number": row.phone_number,

                "customer_name": row.customer_name,

                "transcript": row.transcript,

                "ai_status": row.ai_status.value,

                "ai_response": row.ai_response,

                "order_id": row.order_id,

                "created_at": row.created_at,

            }

            for row in rows

        ]