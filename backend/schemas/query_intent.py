from typing import Literal

from pydantic import BaseModel


class QueryIntent(BaseModel):

    intent: Literal[
        "today_orders",
        "today_sales",
        "inventory_status",
        "low_stock",
        "customer_list",
        "supplier_list",
        "product_search",
        "unknown",
    ]

    product_name: str | None = None

    customer_name: str | None = None