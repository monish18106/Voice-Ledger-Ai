# required imports

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from database.session import get_db
from schemas.audit_response import AuditResponse
from services.audit_query_service import AuditQueryService

router = APIRouter(
    prefix="/audit",
    tags=["Audit"],
)


@router.get(
    "",
    response_model=list[AuditResponse],
)
async def get_audit_logs(
    db: Session = Depends(get_db),
):

    return await AuditQueryService.get_logs(db)