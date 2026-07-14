from datetime import datetime
from typing import Optional

from pydantic import BaseModel, ConfigDict


class WhatsAppEvent(BaseModel):

    model_config = ConfigDict(from_attributes=True)

    message_id: str

    phone_number_id: str

    sender_number: str

    message_type: str

    text: Optional[str] = None

    media_id: Optional[str] = None

    mime_type: Optional[str] = None

    timestamp: Optional[datetime] = None