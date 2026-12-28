# required imports

from datetime import datetime
from uuid import UUID

from pydantic import BaseModel


class CommunicationResponse(BaseModel):

    id: UUID

    source: str

    phone_number: str | None

    customer_name: str | None

    transcript: str

    ai_status: str

    ai_response: dict | None

    order_id: UUID | None

    created_at: datetime