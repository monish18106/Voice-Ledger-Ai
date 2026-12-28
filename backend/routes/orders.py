# required imports

from uuid import UUID

from fastapi import APIRouter
from fastapi import Depends
from fastapi import HTTPException
from sqlalchemy.orm import Session

from database.session import get_db
from schemas.order_response import OrderResponse
from schemas.order_status_update import OrderStatusUpdate
from services.order_query_service import OrderQueryService
from services.order_status_service import OrderStatusService

router = APIRouter(
    prefix="/orders",
    tags=["Orders"],
)


@router.get(
    "",
    response_model=list[OrderResponse],
)
async def get_orders(
    db: Session = Depends(get_db),
):

    return await OrderQueryService.get_orders(db)


@router.put("/{order_id}/status")
async def update_order_status(
    order_id: UUID,
    request: OrderStatusUpdate,
    db: Session = Depends(get_db),
):

    try:

        order = await OrderStatusService.update_status(
            db=db,
            order_id=order_id,
            request=request,
        )

        return {

            "success": True,

            "message": "Order status updated successfully.",

            "order_id": str(order.id),

        }

    except ValueError as e:

        raise HTTPException(
            status_code=404,
            detail=str(e),
        )