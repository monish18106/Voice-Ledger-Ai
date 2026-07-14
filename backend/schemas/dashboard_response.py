from decimal import Decimal

from pydantic import BaseModel


class DashboardCard(BaseModel):

    today_orders: int

    today_revenue: Decimal

    customers: int

    products: int

    pending_orders: int

    low_stock: int


class RecentOrder(BaseModel):

    order_number: str

    customer_name: str

    total_amount: Decimal

    status: str


class LowStockProduct(BaseModel):

    product_name: str

    quantity_available: int


class DashboardResponse(DashboardCard):

    recent_orders: list[RecentOrder]

    low_stock_products: list[LowStockProduct]