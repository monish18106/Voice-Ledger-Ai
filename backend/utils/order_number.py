from datetime import datetime

from sqlalchemy.orm import Session

from models.order import Order


def generate_order_number(db: Session) -> str:
    """
    Generate a unique order number.

    Example:
    ORD-20260713-000001
    """

    today = datetime.now().strftime("%Y%m%d")

    count = db.query(Order).count() + 1

    return f"ORD-{today}-{count:06d}"