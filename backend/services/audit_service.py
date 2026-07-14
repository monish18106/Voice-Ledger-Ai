from uuid import UUID

from sqlalchemy.orm import Session

from config.logging import logger
from models.audit_log import AuditLog


class AuditService:

    @classmethod
    async def create_log(
        cls,
        db: Session,
        user_id: UUID,
        action: str,
        table_name: str,
        record_id: UUID,
        old_value: dict | None = None,
        new_value: dict | None = None,
    ) -> AuditLog:
        """
        Create an audit log.

        Note:
        Do NOT commit here.
        OrderService controls the transaction.
        """

        audit = AuditLog(
            user_id=user_id,
            action=action,
            table_name=table_name,
            record_id=record_id,
            old_value=old_value,
            new_value=new_value,
        )

        db.add(audit)

        db.flush()

        logger.info(
            f"Audit log created: {action}"
        )

        return audit