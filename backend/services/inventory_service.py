from sqlalchemy.orm import Session

from config.logging import logger
from models.inventory import Inventory
from models.product import Product


class InventoryService:

    @classmethod
    async def get_inventory(
        cls,
        db: Session,
        product_id,
    ):

        return (
            db.query(Inventory)
            .filter(
                Inventory.product_id == product_id
            )
            .first()
        )

    @classmethod
    async def reduce_stock(
        cls,
        db: Session,
        product: Product,
        quantity: int,
    ):

        inventory = await cls.get_inventory(
            db,
            product.id,
        )

        if inventory is None:
            raise ValueError(
                f"No inventory found for product '{product.name}'."
            )

        if inventory.quantity_available < quantity:
            raise ValueError(
                f"Insufficient stock for product '{product.name}'. "
                f"Available: {inventory.quantity_available}, "
                f"Requested: {quantity}"
            )

        inventory.quantity_available -= quantity

        db.flush()

        db.refresh(inventory)

        logger.info(
            f"Inventory updated successfully: "
            f"{product.name} -> {inventory.quantity_available}"
        )

        return inventory

    @classmethod
    async def add_stock(
        cls,
        db: Session,
        product_id,
        quantity: int,
    ):

        inventory = await cls.get_inventory(
            db,
            product_id,
        )

        if inventory is None:
            raise ValueError(
                "Inventory not found."
            )

        inventory.quantity_available += quantity

        db.commit()

        db.refresh(inventory)

        logger.info(
            f"Added {quantity} units."
        )

        return inventory

    @classmethod
    async def update_inventory(
        cls,
        db: Session,
        product_id,
        minimum_stock: int,
        reorder_level: int,
        warehouse_location: str | None,
    ):

        inventory = await cls.get_inventory(
            db,
            product_id,
        )

        if inventory is None:
            raise ValueError(
                "Inventory not found."
            )

        inventory.minimum_stock = minimum_stock
        inventory.reorder_level = reorder_level
        inventory.warehouse_location = warehouse_location

        db.commit()

        db.refresh(inventory)

        logger.info(
            "Inventory updated."
        )

        return inventory

    @classmethod
    async def delete_inventory(
        cls,
        db: Session,
        product_id,
    ):

        inventory = await cls.get_inventory(
            db,
            product_id,
        )

        if inventory is None:
            raise ValueError(
                "Inventory not found."
            )

        db.delete(inventory)

        db.commit()

        logger.info(
            "Inventory deleted."
        )

        return True