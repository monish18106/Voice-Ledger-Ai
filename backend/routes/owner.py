# required imports

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from database.session import get_db
from schemas.owner_query import OwnerQuery
from schemas.owner_response import OwnerResponse
from services.query_engine import QueryEngine

router = APIRouter(
    prefix="/owner",
    tags=["Owner AI"],
)


@router.post(
    "/query",
    response_model=OwnerResponse,
)
async def owner_query(
    query: OwnerQuery,
    db: Session = Depends(get_db),
):

    return await QueryEngine.process(
        db=db,
        query=query,
    )