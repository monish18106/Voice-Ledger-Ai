from sqlalchemy.orm import Session

from models.product import Product
from models.transaction import Transaction


class TransactionQueryService:

    @classmethod
    async def get_transactions(
        cls,
        db: Session,
    ):

        rows = (
            db.query(
                Product.name.label("product_name"),
                Transaction.transaction_type,
                Transaction.quantity,
                Transaction.reference_type,
                Transaction.remarks,
                Transaction.created_at,
            )
            .join(
                Product,
                Transaction.product_id == Product.id,
            )
            .order_by(
                Transaction.created_at.desc()
            )
            .all()
        )

        return [
            {
                "product_name": row.product_name,
                "transaction_type": row.transaction_type.value,
                "quantity": row.quantity,
                "reference": (
                    f"{row.reference_type.title()} "
                    f"{row.remarks.replace('Order ', '')}"
                    if row.reference_type and row.remarks
                    else None
                ),
                "remarks": row.remarks,
                "created_at": row.created_at,
            }
            for row in rows
        ]
    