from datetime import datetime
from typing import Optional
from uuid import UUID

from pydantic import BaseModel, ConfigDict

from models.enums import CallStatus


class CallEvent(BaseModel):

    model_config = ConfigDict(from_attributes=True)

    provider_name: str
    provider_call_id: str

    caller_number: str
    receiver_number: str

    status: CallStatus

    recording_url: Optional[str] = None

    started_at: Optional[datetime] = None

    ended_at: Optional[datetime] = None

    duration: Optional[int] = None

    customer_id: Optional[UUID] = None