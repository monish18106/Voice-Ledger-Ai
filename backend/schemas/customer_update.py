# required imports

from pydantic import BaseModel


class CustomerUpdate(BaseModel):

    name: str

    phone: str |None = None

    email: str | None = None

    address: str | None = None

    notes: str | None = None