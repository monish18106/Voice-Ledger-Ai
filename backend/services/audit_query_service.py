from sqlalchemy.orm import Session

from models.audit_log import AuditLog
from models.user import User


class AuditQueryService:

    @classmethod
    async def get_logs(
        cls,
        db: Session,
    ):

        rows = (
            db.query(
                AuditLog.action,
                User.full_name.label("user_name"),
                AuditLog.table_name,
                AuditLog.new_value,
                AuditLog.created_at,
            )
            .join(
                User,
                AuditLog.user_id == User.id,
            )
            .order_by(
                AuditLog.created_at.desc()
            )
            .all()
        )

        result = []

        for row in rows:

            record = ""

            if row.new_value:

                if "order_number" in row.new_value:
                    record = row.new_value["order_number"]

                elif "name" in row.new_value:
                    record = row.new_value["name"]

                else:
                    record = "Record"

            result.append(
                {
                    "action": row.action,
                    "user_name": row.user_name,
                    "table_name": row.table_name,
                    "record": record,
                    "created_at": row.created_at,
                }
            )

        return result