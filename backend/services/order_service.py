from decimal import Decimal
from uuid import UUID

from sqlalchemy.orm import Session

from config import settings
from config.logging import logger

from models.customer import Customer
from models.enums import OrderStatus
from models.order import Order
from models.order_item import OrderItem
from models.product import Product

from schemas.ai_schema import AIResponse

from services.audit_service import AuditService
from services.inventory_service import InventoryService
from services.transaction_service import TransactionService

from utils.order_number import generate_order_number


class OrderService:

    @classmethod
    async def create_order(
        cls,
        db: Session,
        customer: Customer,
        product: Product,
        ai: AIResponse,
    ) -> Order:

        try:

            quantity = ai.quantity or 1

            unit_price = Decimal(product.selling_price)

            subtotal = unit_price * quantity

            # -------------------------
            # Create Order
            # -------------------------
            order = Order(
                customer_id=customer.id,
                order_number=generate_order_number(db),
                status=OrderStatus.PENDING,
                total_amount=subtotal,
                notes=ai.notes,
            )

            db.add(order)

            # Generate order.id
            db.flush()

            # -------------------------
            # Create Order Item
            # -------------------------
            order_item = OrderItem(
                order_id=order.id,
                product_id=product.id,
                quantity=quantity,
                unit_price=unit_price,
                subtotal=subtotal,
            )

            db.add(order_item)

            db.flush()

            # -------------------------
            # Reduce Inventory
            # -------------------------
            await InventoryService.reduce_stock(
                db=db,
                product=product,
                quantity=quantity,
            )

            # -------------------------
            # Record Transaction
            # -------------------------
            await TransactionService.create_sale_transaction(
                db=db,
                product=product,
                order=order,
                quantity=quantity,
            )

            # -------------------------
            # Audit Log
            # -------------------------
            await AuditService.create_log(
                db=db,
                user_id=UUID(settings.system_user_id),
                action="CREATE_ORDER",
                table_name="orders",
                record_id=order.id,
                new_value={
                    "order_number": order.order_number,
                    "customer_id": str(customer.id),
                    "product_id": str(product.id),
                    "quantity": quantity,
                    "unit_price": str(unit_price),
                    "total_amount": str(subtotal),
                },
            )

            # -------------------------
            # Commit Entire Transaction
            # -------------------------
            db.commit()

            db.refresh(order)

            logger.info(
                f"Order created successfully: {order.order_number}"
            )

            return order

        except Exception as e:

            db.rollback()

            logger.exception(
                f"Failed to create order: {e}"
            )

            raise