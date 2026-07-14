from datetime import date

from sqlalchemy import func
from sqlalchemy.orm import Session

from models.customer import Customer
from models.inventory import Inventory
from models.order import Order
from models.product import Product
from models.order_item import OrderItem


class DashboardQueryService:

    @classmethod
    async def get_dashboard(
        cls,
        db: Session,
    ):

        today = date.today()

        today_orders = (
            db.query(Order)
            .filter(
                func.date(Order.order_date) == today
            )
            .count()
        )

        today_revenue = (
            db.query(
                func.coalesce(
                    func.sum(Order.total_amount),
                    0,
                )
            )
            .filter(
                func.date(Order.order_date) == today
            )
            .scalar()
        )

        customers = db.query(Customer).count()

        products = db.query(Product).count()

        pending_orders = (
            db.query(Order)
            .filter(
                Order.status == "pending"
            )
            .count()
        )

        low_stock = (
            db.query(Inventory)
            .filter(
                Inventory.quantity_available <= Inventory.minimum_stock
            )
            .count()
        )

        recent_orders = (

            db.query(
                Order.order_number,
                Customer.name.label("customer_name"),
                Order.total_amount,
                Order.status,
            )

            .join(
                Customer,
                Order.customer_id == Customer.id,
            )

            .order_by(
                Order.order_date.desc()
            )

            .limit(5)

            .all()

        )

        low_stock_products = (

            db.query(
                Product.name.label("product_name"),
                Inventory.quantity_available,
            )

            .join(
                Inventory,
                Product.id == Inventory.product_id,
            )

            .filter(
                Inventory.quantity_available <= Inventory.minimum_stock
            )

            .order_by(
                Inventory.quantity_available
            )

            .limit(5)

            .all()

        )

        return {

            "today_orders": today_orders,

            "today_revenue": today_revenue,

            "customers": customers,

            "products": products,

            "pending_orders": pending_orders,

            "low_stock": low_stock,

            "recent_orders": [

                {

                    "order_number": row.order_number,

                    "customer_name": row.customer_name,

                    "total_amount": row.total_amount,

                    "status": row.status.value
                    if hasattr(row.status, "value")
                    else row.status,

                }

                for row in recent_orders

            ],

            "low_stock_products": [

                {

                    "product_name": row.product_name,

                    "quantity_available": row.quantity_available,

                }

                for row in low_stock_products

            ],

        }