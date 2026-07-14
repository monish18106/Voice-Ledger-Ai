from sqlalchemy.orm import Session

from config.logging import logger
from schemas.owner_query import OwnerQuery
from schemas.owner_response import OwnerResponse
from services.owner_ai_service import OwnerAIService
from services.query_service import QueryService


class QueryEngine:

    @classmethod
    async def process(
        cls,
        db: Session,
        query: OwnerQuery,
    ) -> OwnerResponse:

        intent = await OwnerAIService.process_question(query)

        logger.info(
            f"Owner intent: {intent.intent}"
        )

        match intent.intent:

            case "today_orders":

                count = await QueryService.today_orders(db)

                return OwnerResponse(
                    intent=intent.intent,
                    answer=f"You received {count} orders today.",
                )

            case "inventory_status":

                product = await QueryService.inventory_status(
                    db=db,
                    product_name=intent.product_name,
                )

                if product is None:

                    return OwnerResponse(
                        intent=intent.intent,
                        answer="Product not found.",
                    )

                name, quantity = product

                return OwnerResponse(
                    intent=intent.intent,
                    answer=f"{name} currently has {quantity} units in stock.",
                )

            case "low_stock":

                products = await QueryService.low_stock(db)

                if not products:

                    return OwnerResponse(
                        intent=intent.intent,
                        answer="There are no low stock products.",
                    )

                result = "\n".join(
                    f"{name} : {qty}"
                    for name, qty in products
                )

                return OwnerResponse(
                    intent=intent.intent,
                    answer=result,
                )

            case "customer_list":

                customers = await QueryService.customer_list(db)

                if not customers:

                    return OwnerResponse(
                        intent=intent.intent,
                        answer="No customers found.",
                    )

                result = "\n".join(
                    customer.name
                    for customer in customers
                )

                return OwnerResponse(
                    intent=intent.intent,
                    answer=result,
                )

            case "supplier_list":

                suppliers = await QueryService.supplier_list(db)

                if not suppliers:

                    return OwnerResponse(
                        intent=intent.intent,
                        answer="No suppliers found.",
                    )

                result = "\n".join(
                    supplier.name
                    for supplier in suppliers
                )

                return OwnerResponse(
                    intent=intent.intent,
                    answer=result,
                )

            case _:

                return OwnerResponse(
                    intent="unknown",
                    answer="Sorry, I couldn't understand the question.",
                )