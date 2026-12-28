# required imports

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from database.session import get_db
from schemas.transaction_response import TransactionResponse
from services.transaction_query_service import TransactionQueryService

router = APIRouter(
    prefix="/transactions",
    tags=["Transactions"],
)


@router.get(
    "",
    response_model=list[TransactionResponse],
)
async def get_transactions(
    db: Session = Depends(get_db),
):

    return await TransactionQueryService.get_transactions(db)