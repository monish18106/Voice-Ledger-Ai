# required imports

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from database.session import get_db
from schemas.supplier_response import SupplierResponse
from services.supplier_query_service import SupplierQueryService

router = APIRouter(
    prefix="/suppliers",
    tags=["Suppliers"],
)


@router.get(
    "",
    response_model=list[SupplierResponse],
)
async def get_suppliers(
    db: Session = Depends(get_db),
):

    return await SupplierQueryService.get_suppliers(
        db
    )