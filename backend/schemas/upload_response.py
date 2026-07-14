from pydantic import BaseModel


class UploadResponse(BaseModel):

    success: bool

    transcript: str

    intent: str

    result: dict