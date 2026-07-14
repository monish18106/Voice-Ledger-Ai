from datetime import datetime
from decimal import Decimal
from uuid import UUID

from pydantic import BaseModel


class OrderResponse(BaseModel):

    order_id: UUID

    order_number: str

    customer_name: str

    product_name: str

    quantity: int

    unit_price: Decimal

    total_amount: Decimal

    status: str

    order_date: datetime