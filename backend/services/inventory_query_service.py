from sqlalchemy.orm import Session

from models.inventory import Inventory
from models.product import Product


class InventoryQueryService:

    @classmethod
    async def get_inventory(
        cls,
        db: Session,
    ):

        rows = (
            db.query(
                Product.id.label("product_id"),
                Product.name.label("product_name"),
                Inventory.quantity_available,
                Inventory.minimum_stock,
                Inventory.reorder_level,
                Inventory.warehouse_location,
                Inventory.created_at,
                Inventory.updated_at,
            )
            .join(
                Product,
                Inventory.product_id == Product.id,
            )
            .order_by(
                Product.name
            )
            .all()
        )

        return [
            {
                "product_id": row.product_id,
                "product_name": row.product_name,
                "quantity_available": row.quantity_available,
                "minimum_stock": row.minimum_stock,
                "reorder_level": row.reorder_level,
                "warehouse_location": row.warehouse_location,
                "created_at": row.created_at,
                "updated_at": row.updated_at,
            }
            for row in rows
        ]