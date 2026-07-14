from sqlalchemy.orm import Session

from models.customer import Customer


class CustomerQueryService:

    @classmethod
    async def get_customers(
        cls,
        db: Session,
    ):

        return (
            db.query(Customer)
            .order_by(Customer.created_at.desc())
            .all()
        )