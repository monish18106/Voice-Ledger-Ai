from pydantic import BaseModel


class OwnerResponse(BaseModel):
    intent: str
    answer: str