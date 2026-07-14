from abc import ABC, abstractmethod
from typing import Any

from schemas.telephony import CallEvent


class BaseTelephonyProvider(ABC):
    """
    Base contract for all telephony providers.
    """

    provider_name: str

    @abstractmethod
    async def parse_webhook(self, payload: dict[str, Any]) -> CallEvent:
        """
        Convert provider-specific webhook payload
        into a provider-neutral CallEvent.
        """
        raise NotImplementedError

    @abstractmethod
    async def validate_webhook(
        self,
        headers: dict[str, Any],
        payload: dict[str, Any],
    ) -> bool:
        """
        Validate incoming webhook request.

        Some providers support signatures,
        others use API keys.

        Return True if valid.
        """
        raise NotImplementedError