# required imports

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from database.session import get_db
from services.dashboard_service import DashboardService
from schemas.dashboard import (
    DashboardResponse,
    RecentOrderResponse,
    RecentTransactionResponse,
    LowStockResponse,
)


router = APIRouter(
    prefix="/dashboard",
    tags=["Dashboard"],
)


@router.get(
    "",
    response_model=DashboardResponse,
)
async def dashboard_summary(
    db: Session = Depends(get_db),
):

    summary = await DashboardService.get_summary(db)

    return DashboardResponse(**summary)


@router.get("/recent-orders", response_model=list[RecentOrderResponse])
async def recent_orders(
    db: Session = Depends(get_db),
):

    orders = await DashboardService.get_recent_orders(db)

    return orders


@router.get("/recent-transactions", response_model=list[RecentTransactionResponse]  )
async def recent_transactions(
    db: Session = Depends(get_db),
):

    transactions = await DashboardService.get_recent_transactions(db)

    return transactions


@router.get("/low-stock", response_model=list[LowStockResponse])
async def low_stock(
    db: Session = Depends(get_db),
):

    inventory = await DashboardService.get_low_stock(db)

    return inventory

@router.get("/analytics")
async def dashboard_analytics(
    db: Session = Depends(get_db),
):

    return {
        "order_status":
        await DashboardService.get_order_status_summary(db)
    }