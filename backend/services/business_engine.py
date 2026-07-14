from sqlalchemy.orm import Session
from services.order_service import OrderService
from config.logging import logger
from schemas.ai_schema import AIResponse
from services.product_service import ProductService
from services.customer_service import CustomerService
from services.supplier_service import SupplierService


class BusinessEngine:
    """
    Routes validated AI responses
    to the appropriate business service.
    """

    @classmethod
    async def process(
        cls,
        db: Session,
        ai_response: AIResponse,
    ):

        logger.info(
            f"Business intent received: {ai_response.intent}"
        )

        match ai_response.intent:

            case "create_customer":

                return await CustomerService.get_or_create_customer(
                    db,
                    ai_response,
                )

            case "create_supplier":

                return await SupplierService.get_or_create_supplier(
                    db,
                    ai_response,
                )

            case "create_order":

                customer = await CustomerService.get_or_create_customer(
                    db,
                    ai_response,
                )

                await SupplierService.get_or_create_supplier(
                    db,
                    ai_response,
                )

                product = await ProductService.get_by_name(
                    db,
                    ai_response.product_name,
                )

                if product is None:

                    logger.error(
                        f"Product '{ai_response.product_name}' not Found."
                    )

                    return {
                        "success": False,
                        "message": f"Product '{ai_response.product_name}' not found.",
                    }

                order = await OrderService.create_order(
                    db=db,
                    customer=customer,
                    product=product,
                    ai=ai_response,
                )
                return {
                    "success": True,
                    "order": {
                        "id": str(order.id),
                        "order_number": order.order_number,
                        "customer": customer.name,
                        "product": product.name,
                        "quantity": ai_response.quantity,
                        "total_amount": float(order.total_amount),
                        "status": order.status.value,
                    },
                }

            case "inventory_update":

                logger.info("Routing to InventoryService")
                return None

            case "create_transaction":

                logger.info("Routing to TransactionService")
                return None

            case "create_return":

                logger.info("Routing to ReturnService")
                return None

            case "owner_query":

                logger.info("Owner query detected")
                return None

            case _:

                logger.warning(
                    f"Unknown intent: {ai_response.intent}"
                )
                return None