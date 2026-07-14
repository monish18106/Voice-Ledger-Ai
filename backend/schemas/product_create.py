from decimal import Decimal
from uuid import UUID

from pydantic import BaseModel


class ProductCreate(BaseModel):

    supplier_id: UUID

    name: str

    sku: str

    description: str | None = None

    unit: str

    purchase_price: Decimal

    selling_price: Decimal

    is_active: bool = True