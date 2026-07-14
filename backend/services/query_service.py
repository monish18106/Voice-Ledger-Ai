from datetime import date

from sqlalchemy import func
from sqlalchemy.orm import Session

from models.customer import Customer
from models.inventory import Inventory
from models.order import Order
from models.product import Product
from models.supplier import Supplier


class QueryService:

    @classmethod
    async def today_orders(
        cls,
        db: Session,
    ) -> int:

        return (
            db.query(func.count(Order.id))
            .filter(
                func.date(Order.order_date) == date.today()
            )
            .scalar()
        )

    @classmethod
    async def inventory_status(
        cls,
        db: Session,
        product_name: str,
    ):

        return (
            db.query(
                Product.name,
                Inventory.quantity_available,
            )
            .join(
                Inventory,
                Product.id == Inventory.product_id,
            )
            .filter(
                func.lower(Product.name)
                == product_name.lower()
            )
            .first()
        )

    @classmethod
    async def low_stock(
        cls,
        db: Session,
    ):

        return (
            db.query(
                Product.name,
                Inventory.quantity_available,
            )
            .join(
                Inventory,
                Product.id == Inventory.product_id,
            )
            .filter(
                Inventory.quantity_available
                <= Inventory.reorder_level
            )
            .all()
        )

    @classmethod
    async def customer_list(
        cls,
        db: Session,
    ):

        return db.query(Customer).all()

    @classmethod
    async def supplier_list(
        cls,
        db: Session,
    ):

        return db.query(Supplier).all()