# required imports

from datetime import datetime
from uuid import UUID
from pydantic import BaseModel, ConfigDict
from typing import Optional
from pydantic import Field

from models.enums import CallStatus

class CallResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: UUID

    provider_name: str

    provider_call_id: str

    caller_number: str

    receiver_number: str

    status: CallStatus

    recording_url: str | None = None

    transcript: str | None = None

    duration: int | None = None

    started_at: datetime | None = None

    ended_at: datetime | None = None

    customer_id: UUID | None = None

    created_at: datetime

class ExotelWebhookRequest(BaseModel):
    """
    Incoming Exotel webhook payload.
    """

    call_sid: str = Field(alias="CallSid")

    from_number: str = Field(alias="From")

    to_number: str = Field(alias="To")

    call_status: str = Field(alias="CallStatus")

    direction: Optional[str] = Field(default=None, alias="Direction")

    start_time: Optional[str] = Field(default=None, alias="StartTime")

    end_time: Optional[str] = Field(default=None, alias="EndTime")

    recording_url: Optional[str] = Field(
        default=None,
        alias="RecordingUrl"
    )

    model_config = ConfigDict(
        populate_by_name=True,
        extra="allow"
    )