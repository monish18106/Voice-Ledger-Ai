from pydantic import BaseModel


class OwnerQuery(BaseModel):
    question: str