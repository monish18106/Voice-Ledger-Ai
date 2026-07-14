from sqlalchemy.orm import Session

from config.logging import logger
from models.inventory import Inventory
from models.product import Product
from schemas.product_create import ProductCreate
from schemas.product_update import ProductUpdate


class ProductService:

    @classmethod
    async def get_by_name(
        cls,
        db: Session,
        product_name: str,
    ):

        if not product_name:
            return None

        product = (
            db.query(Product)
            .filter(Product.name.ilike(product_name))
            .first()
        )

        if product:
            logger.info(
                f"Product found: {product.name}"
            )
        else:
            logger.warning(
                f"Product not found: {product_name}"
            )

        return product

    @classmethod
    async def get_by_sku(
        cls,
        db: Session,
        sku: str,
    ):

        if not sku:
            return None

        product = (
            db.query(Product)
            .filter(Product.sku == sku)
            .first()
        )

        if product:
            logger.info(
                f"Product found: {product.sku}"
            )

        return product

    @classmethod
    async def create_product(
        cls,
        db: Session,
        request: ProductCreate,
    ):

        existing = await cls.get_by_sku(
            db,
            request.sku,
        )

        if existing:
            raise ValueError(
                f"SKU '{request.sku}' already exists."
            )

        existing = await cls.get_by_name(
            db,
            request.name,
        )

        if (
            existing
            and existing.supplier_id == request.supplier_id
        ):
            raise ValueError(
                "Product already exists for this supplier."
            )

        product = Product(
            supplier_id=request.supplier_id,
            name=request.name,
            sku=request.sku,
            description=request.description,
            unit=request.unit,
            purchase_price=request.purchase_price,
            selling_price=request.selling_price,
            is_active=request.is_active,
        )

        db.add(product)

        db.flush()

        inventory = Inventory(
            product_id=product.id,
            quantity_available=0,
            minimum_stock=10,
            reorder_level=20,
            warehouse_location="Main Warehouse",
        )

        db.add(inventory)

        db.commit()

        db.refresh(product)

        logger.info(
            f"Product created successfully: {product.name}"
        )

        return product

    @classmethod
    async def update_product(
        cls,
        db: Session,
        product_id,
        request: ProductUpdate,
    ):

        product = (
            db.query(Product)
            .filter(Product.id == product_id)
            .first()
        )

        if product is None:
            raise ValueError(
                "Product not found."
            )

        product.supplier_id = request.supplier_id
        product.name = request.name
        product.sku = request.sku
        product.description = request.description
        product.unit = request.unit
        product.purchase_price = request.purchase_price
        product.selling_price = request.selling_price
        product.is_active = request.is_active

        db.commit()

        db.refresh(product)

        logger.info(
            f"Product updated successfully: {product.name}"
        )

        return product

    @classmethod
    async def delete_product(
        cls,
        db: Session,
        product_id,
    ):

        product = (
            db.query(Product)
            .filter(Product.id == product_id)
            .first()
        )

        if product is None:
            raise ValueError(
                "Product not found."
            )

        inventory = (
            db.query(Inventory)
            .filter(
                Inventory.product_id == product.id
            )
            .first()
        )

        if inventory:
            db.delete(inventory)

        db.delete(product)

        db.commit()

        logger.info(
            f"Product deleted successfully: {product.name}"
        )

        return True