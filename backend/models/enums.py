# required imports

from enum import Enum


class UserRole(str, Enum):
    OWNER = "owner"
    MANAGER = "manager"
    EMPLOYEE = "employee"


class OrderStatus(str, Enum):
    PENDING = "pending"
    CONFIRMED = "confirmed"
    COMPLETED = "completed"
    CANCELLED = "cancelled"


class CallStatus(str, Enum):
    INITIATED = "initiated"
    RINGING = "ringing"
    ANSWERED = "answered"
    COMPLETED = "completed"
    MISSED = "missed"
    FAILED = "failed"


class ReturnStatus(str, Enum):
    REQUESTED = "requested"
    APPROVED = "approved"
    REJECTED = "rejected"
    COMPLETED = "completed"


class TransactionType(str, Enum):
    PURCHASE = "purchase"
    SALE = "sale"
    RETURN = "return"
    ADJUSTMENT = "adjustment"
    MANUAL_UPDATE = "manual_update"

class CommunicationSource(str, Enum):

    AUDIO_UPLOAD = "audio_upload"

    WHATSAPP = "whatsapp"

    VOICE_CALL = "voice_call"


class AIProcessingStatus(str, Enum):

    PENDING = "pending"

    PROCESSING = "processing"

    SUCCESS = "success"

    FAILED = "failed"

    IGNORED = "ignored"