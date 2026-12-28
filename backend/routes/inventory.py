# required imports

from uuid import UUID

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from database.session import get_db
from schemas.inventory_response import InventoryResponse
from schemas.inventory_update import InventoryUpdate
from schemas.stock_update import StockUpdate
from services.inventory_query_service import InventoryQueryService
from services.inventory_service import InventoryService

router = APIRouter(
    prefix="/inventory",
    tags=["Inventory"],
)


@router.get(
    "",
    response_model=list[InventoryResponse],
)
async def get_inventory(
    db: Session = Depends(get_db),
):

    return await InventoryQueryService.get_inventory(db)


@router.put("/{product_id}/stock")
async def add_stock(
    product_id: UUID,
    request: StockUpdate,
    db: Session = Depends(get_db),
):

    inventory = await InventoryService.add_stock(
        db=db,
        product_id=product_id,
        quantity=request.quantity,
    )

    return {
        "success": True,
        "message": "Stock updated successfully.",
        "inventory": inventory,
    }


@router.put("/{product_id}")
async def update_inventory(
    product_id: UUID,
    request: InventoryUpdate,
    db: Session = Depends(get_db),
):

    inventory = await InventoryService.update_inventory(
        db=db,
        product_id=product_id,
        minimum_stock=request.minimum_stock,
        reorder_level=request.reorder_level,
        warehouse_location=request.warehouse_location,
    )

    return {
        "success": True,
        "message": "Inventory updated successfully.",
        "inventory": inventory,
    }


@router.delete("/{product_id}")
async def delete_inventory(
    product_id: UUID,
    db: Session = Depends(get_db),
):

    await InventoryService.delete_inventory(
        db=db,
        product_id=product_id,
    )

    return {
        "success": True,
        "message": "Inventory deleted successfully.",
    }