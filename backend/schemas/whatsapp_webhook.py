from typing import Any

from pydantic import BaseModel, ConfigDict


class WhatsAppWebhookRequest(BaseModel):
    model_config = ConfigDict(extra="allow")

    object: str
    entry: list[dict[str, Any]]