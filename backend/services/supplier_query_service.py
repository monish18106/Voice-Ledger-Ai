from sqlalchemy.orm import Session

from models.supplier import Supplier


class SupplierQueryService:

    @classmethod
    async def get_suppliers(
        cls,
        db: Session,
    ):

        suppliers = (

            db.query(Supplier)

            .order_by(Supplier.name)

            .all()

        )

        return suppliers