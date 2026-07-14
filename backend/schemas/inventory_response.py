from datetime import datetime
from uuid import UUID

from pydantic import BaseModel


class InventoryResponse(BaseModel):

    product_id: UUID

    product_name: str

    quantity_available: int

    minimum_stock: int

    reorder_level: int

    warehouse_location: str | None

    created_at: datetime

    updated_at: datetime