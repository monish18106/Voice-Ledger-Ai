from datetime import datetime

from pydantic import BaseModel


class TransactionResponse(BaseModel):

    product_name: str

    transaction_type: str

    quantity: int

    reference: str | None

    remarks: str | None

    created_at: datetime