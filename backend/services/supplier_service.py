from sqlalchemy.orm import Session

from config.logging import logger
from models.supplier import Supplier
from schemas.ai_schema import AIResponse


class SupplierService:

    @classmethod
    async def get_by_name(
        cls,
        db: Session,
        name: str,
    ):

        return (
            db.query(Supplier)
            .filter(Supplier.name.ilike(name))
            .first()
        )

    @classmethod
    async def create_supplier(
        cls,
        db: Session,
        ai: AIResponse,
    ):

        supplier = Supplier(
            name=ai.supplier_name,
        )

        db.add(supplier)
        db.commit()
        db.refresh(supplier)

        logger.info(
            f"Supplier created: {supplier.name}"
        )

        return supplier

    @classmethod
    async def get_or_create_supplier(
        cls,
        db: Session,
        ai: AIResponse,
    ):

        if not ai.supplier_name:
            return None

        supplier = await cls.get_by_name(
            db,
            ai.supplier_name,
        )

        if supplier:

            logger.info(
                f"Existing supplier found: {supplier.name}"
            )

            return supplier

        return await cls.create_supplier(
            db,
            ai,
        )