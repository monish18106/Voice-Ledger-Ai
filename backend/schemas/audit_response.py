# required imports

from datetime import datetime

from pydantic import BaseModel


class AuditResponse(BaseModel):

    action: str

    user_name: str

    table_name: str

    record: str

    created_at: datetime