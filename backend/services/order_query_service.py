from sqlalchemy.orm import Session

from models.customer import Customer
from models.order import Order
from models.order_item import OrderItem
from models.product import Product


class OrderQueryService:

    @classmethod
    async def get_orders(
        cls,
        db: Session,
    ):

        rows = (
            db.query(
                Order.id.label("order_id"),
                Order.order_number,
                Customer.name.label("customer_name"),
                Product.name.label("product_name"),
                OrderItem.quantity,
                OrderItem.unit_price,
                Order.total_amount,
                Order.status,
                Order.order_date,
            )
            .join(
                Customer,
                Order.customer_id == Customer.id,
            )
            .join(
                OrderItem,
                Order.id == OrderItem.order_id,
            )
            .join(
                Product,
                OrderItem.product_id == Product.id,
            )
            .order_by(
                Order.order_date.desc()
            )
            .all()
        )

        return [
            {
                "order_id": row.order_id,
                "order_number": row.order_number,
                "customer_name": row.customer_name,
                "product_name": row.product_name,
                "quantity": row.quantity,
                "unit_price": row.unit_price,
                "total_amount": row.total_amount,
                "status": row.status.value
                if hasattr(row.status, "value")
                else row.status,
                "order_date": row.order_date,
            }
            for row in rows
        ]