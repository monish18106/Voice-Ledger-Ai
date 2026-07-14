from datetime import date, datetime
from decimal import Decimal
from uuid import UUID

from pydantic import BaseModel

from models.enums import OrderStatus, TransactionType


class DashboardResponse(BaseModel):

    today_orders: int
    customers: int
    suppliers: int
    products: int
    inventory_items: int
    transactions: int


class RecentOrderResponse(BaseModel):

    id: UUID
    order_number: str
    order_date: datetime
    delivery_date: date | None
    status: OrderStatus
    total_amount: Decimal

    model_config = {
        "from_attributes": True,
    }


class RecentTransactionResponse(BaseModel):

    id: UUID
    product_id: UUID
    transaction_type: TransactionType
    quantity: int
    created_at: datetime

    model_config = {
        "from_attributes": True,
    }


class LowStockResponse(BaseModel):

    id: UUID
    product_id: UUID
    quantity_available: int
    minimum_stock: int
    reorder_level: int

    model_config = {
        "from_attributes": True,
    }