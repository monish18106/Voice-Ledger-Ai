from pydantic import BaseModel


class InventoryUpdate(BaseModel):

    minimum_stock: int

    reorder_level: int

    warehouse_location: str | None = None