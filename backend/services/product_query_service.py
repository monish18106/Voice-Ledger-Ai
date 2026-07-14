from sqlalchemy.orm import Session

from models.product import Product
from models.supplier import Supplier


class ProductQueryService:

    @classmethod
    async def get_products(
        cls,
        db: Session,
    ):

        rows = (
            db.query(
                Product.id.label("product_id"),
                Product.supplier_id,
                Product.name,
                Supplier.name.label("supplier_name"),
                Product.sku,
                Product.description,
                Product.unit,
                Product.purchase_price,
                Product.selling_price,
                Product.is_active,
                Product.created_at,
            )
            .join(
                Supplier,
                Product.supplier_id == Supplier.id,
            )
            .order_by(
                Product.created_at.desc()
            )
            .all()
        )

        return [
            {
                "product_id": row.product_id,
                "supplier_id": row.supplier_id,
                "name": row.name,
                "supplier_name": row.supplier_name,
                "sku": row.sku,
                "description": row.description,
                "unit": row.unit,
                "purchase_price": row.purchase_price,
                "selling_price": row.selling_price,
                "is_active": row.is_active,
                "created_at": row.created_at,
            }
            for row in rows
        ]