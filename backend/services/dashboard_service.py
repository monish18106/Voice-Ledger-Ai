from datetime import date

from sqlalchemy import func
from sqlalchemy.orm import Session

from models.customer import Customer
from models.inventory import Inventory
from models.order import Order
from models.product import Product
from models.supplier import Supplier
from models.transaction import Transaction


class DashboardService:

    @classmethod
    async def get_summary(
        cls,
        db: Session,
    ):

        return {

            "today_orders":
            db.query(func.count(Order.id))
            .filter(
                func.date(Order.order_date) == date.today()
            )
            .scalar(),

            "customers":
            db.query(func.count(Customer.id))
            .scalar(),

            "suppliers":
            db.query(func.count(Supplier.id))
            .scalar(),

            "products":
            db.query(func.count(Product.id))
            .scalar(),

            "inventory_items":
            db.query(func.count(Inventory.id))
            .scalar(),

            "transactions":
            db.query(func.count(Transaction.id))
            .scalar(),

        }
    @classmethod
    async def get_recent_orders(
        cls,
        db: Session,
    ):

        return (
            db.query(Order)
            .order_by(Order.created_at.desc())
            .limit(5)
            .all()
        )
    @classmethod
    async def get_recent_transactions(
        cls,
        db: Session,
    ):

        return (
            db.query(Transaction)
            .order_by(Transaction.created_at.desc())
            .limit(5)
            .all()
        )
    @classmethod
    async def get_low_stock(
        cls,
        db: Session,
    ):

        return (
            db.query(Inventory)
            .filter(
                Inventory.quantity_available <=
                Inventory.minimum_stock
            )
            .order_by(
                Inventory.quantity_available.asc()
            )
            .limit(5)
            .all()
        )
    @classmethod
    async def get_order_status_summary(
        cls,
        db: Session,
    ):

        rows = (
            db.query(
                Order.status,
                func.count(Order.id),
            )
            .group_by(Order.status)
            .all()
        )

        return {
            row[0].value: row[1]
            for row in rows
        }