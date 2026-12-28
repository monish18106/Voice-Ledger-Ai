# required imports

from fastapi import APIRouter
from fastapi import Depends
from sqlalchemy.orm import Session

from database.session import get_db

from schemas.communication_response import CommunicationResponse

from services.communication_query_service import (
    CommunicationQueryService,
)

router = APIRouter(

    prefix="/communications",

    tags=["Communication History"],

)


@router.get(

    "",

    response_model=list[CommunicationResponse],

)
async def get_communications(

    db: Session = Depends(get_db),

):

    return await CommunicationQueryService.get_all(db)