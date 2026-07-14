from models.enums import OrderStatus

from pydantic import BaseModel


class OrderStatusUpdate(BaseModel):

    status: OrderStatus