from sqlalchemy import or_
from sqlalchemy.orm import Session
from schemas.customer_create import CustomerCreate
from schemas.customer_update import CustomerUpdate
from models.order import Order
from config.logging import logger
from models.customer import Customer
from schemas.ai_schema import AIResponse


class CustomerService:

    @classmethod
    async def get_by_name(
        cls,
        db: Session,
        name: str,
    ):

        return (
            db.query(Customer)
            .filter(Customer.name.ilike(name))
            .first()
        )

    @classmethod
    async def get_by_phone(
        cls,
        db: Session,
        phone: str,
    ):

        return (
            db.query(Customer)
            .filter(Customer.phone == phone)
            .first()
        )

    @classmethod
    async def create_customer(
        cls,
        db: Session,
        ai: AIResponse,
    ):

        customer = Customer(
            name=ai.customer_name,
            phone=ai.phone,
            email=None,
            address=ai.address,
            notes=ai.notes,
        )

        db.add(customer)
        db.commit()
        db.refresh(customer)

        logger.info(
            f"Customer created: {customer.name}"
        )

        return customer

    @classmethod
    async def get_or_create_customer(
        cls,
        db: Session,
        ai: AIResponse,
    ):

        customer = None

        if ai.phone:

            customer = await cls.get_by_phone(
                db,
                ai.phone,
            )

        if not customer and ai.customer_name:

            customer = await cls.get_by_name(
                db,
                ai.customer_name,
            )

        if customer:

            logger.info(
                f"Existing customer found: {customer.name}"
            )

            return customer

        logger.info("Creating new customer.")

        return await cls.create_customer(
            db,
            ai,
        )
    @classmethod
    async def create_customer_manual(
        cls,
        db: Session,
        request: CustomerCreate,
    ):

        duplicate = (
            db.query(Customer)
            .filter(
                or_(
                    Customer.phone == request.phone,
                    Customer.email == request.email,
                )
            )
            .first()
        )

        if duplicate:

            raise ValueError(
                "Customer already exists."
            )

        customer = Customer(
            name=request.name,
            phone=request.phone,
            email=request.email,
            address=request.address,
            notes=request.notes,
        )

        db.add(customer)

        db.commit()

        db.refresh(customer)

        logger.info(
            f"Customer created: {customer.name}"
        )

        return customer

    @classmethod
    async def update_customer(
        cls,
        db: Session,
        customer_id,
        request: CustomerUpdate,
    ):

        customer = (
            db.query(Customer)
            .filter(Customer.id == customer_id)
            .first()
        )

        if customer is None:

            raise ValueError(
                "Customer not found."
            )

        customer.name = request.name
        customer.phone = request.phone
        customer.email = request.email
        customer.address = request.address
        customer.notes = request.notes

        db.commit()

        db.refresh(customer)

        logger.info(
            f"Customer updated: {customer.name}"
        )

        return customer