# required imports

from datetime import datetime
from uuid import UUID

from pydantic import BaseModel
from pydantic import ConfigDict


class CustomerResponse(BaseModel):

    id: UUID

    name: str

    phone: str | None

    email: str | None

    address: str | None

    notes: str | None

    created_at: datetime

    model_config = ConfigDict(
        from_attributes=True,
    )