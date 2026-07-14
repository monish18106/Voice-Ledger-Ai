from datetime import datetime
from uuid import UUID

from pydantic import BaseModel


class SupplierResponse(BaseModel):

    id: UUID

    name: str

    phone: str | None

    email: str | None

    address: str | None

    created_at: datetime