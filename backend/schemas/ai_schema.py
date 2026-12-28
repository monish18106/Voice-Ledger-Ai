# required imports

# required imports

from typing import Optional

from pydantic import BaseModel


class AIResponse(BaseModel):

    intent: str

    confidence: float = 0.0

    customer_name: Optional[str] = None

    supplier_name: Optional[str] = None

    phone: Optional[str] = None

    product_name: Optional[str] = None

    quantity: Optional[int] = None

    unit: Optional[str] = None

    price_per_unit: Optional[float] = None

    amount: Optional[float] = None

    payment_method: Optional[str] = None

    delivery_date: Optional[str] = None

    address: Optional[str] = None

    notes: Optional[str] = None

    raw_transcript: Optional[str] = None