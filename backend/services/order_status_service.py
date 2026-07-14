from sqlalchemy.orm import Session

from config.logging import logger
from models.order import Order
from schemas.order_status_update import OrderStatusUpdate


class OrderStatusService:

    @classmethod
    async def update_status(
        cls,
        db: Session,
        order_id,
        request: OrderStatusUpdate,
    ):

        order = (
            db.query(Order)
            .filter(Order.id == order_id)
            .first()
        )

        if order is None:

            raise ValueError(
                "Order not found."
            )

        order.status = request.status

        db.commit()

        db.refresh(order)

        logger.info(
            f"Order status updated: {order.order_number}"
        )

        return order