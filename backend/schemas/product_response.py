from datetime import datetime
from decimal import Decimal
from uuid import UUID

from pydantic import BaseModel


class ProductResponse(BaseModel):

    product_id: UUID

    supplier_id: UUID

    name: str

    supplier_name: str

    sku: str

    description: str | None

    unit: str

    purchase_price: Decimal

    selling_price: Decimal

    is_active: bool

    created_at: datetime