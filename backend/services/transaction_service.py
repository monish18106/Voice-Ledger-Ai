from sqlalchemy.orm import Session

from config.logging import logger
from models.enums import TransactionType
from models.order import Order
from models.product import Product
from models.transaction import Transaction


class TransactionService:

    @classmethod
    async def create_sale_transaction(
        cls,
        db: Session,
        product: Product,
        order: Order,
        quantity: int,
    ) -> Transaction:

        transaction = Transaction(
            product_id=product.id,
            transaction_type=TransactionType.SALE,
            quantity=quantity,
            reference_id=order.id,
            reference_type="order",
            remarks=f"Order {order.order_number}",
        )

        db.add(transaction)

        db.flush()

        logger.info(
            f"Sale transaction created for {order.order_number}"
        )

        return transaction

    @classmethod
    async def create_manual_stock_transaction(
        cls,
        db: Session,
        product: Product,
        quantity: int,
        remarks: str,
    ) -> Transaction:

        transaction = Transaction(
            product_id=product.id,
            transaction_type=TransactionType.MANUAL_UPDATE,
            quantity=quantity,
            reference_id=None,
            reference_type="inventory",
            remarks=remarks,
        )

        db.add(transaction)

        db.flush()

        logger.info(
            f"Manual stock transaction created for {product.name}"
        )

        return transaction