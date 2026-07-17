"""Domain enumerations shared across layers."""
from enum import Enum


class Role(str, Enum):
    """RBAC roles available in the platform."""

    EMPLOYEE = "employee"
    MANAGER = "manager"
    HR = "hr"
    EXECUTIVE = "executive"
    SUPER_ADMIN = "super_admin"
    AUDITOR = "auditor"


class MessageType(str, Enum):
    """Categories of message an employee can submit."""

    COMPLAINT = "complaint"
    SUGGESTION = "suggestion"
    COMPLIMENT = "compliment"
    ALERT = "alert"
    IDEA = "idea"
    INCIDENT = "incident"
    HR_REQUEST = "hr_request"


class Priority(str, Enum):
    """Message priority levels."""

    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"


class Confidentiality(str, Enum):
    """Confidentiality level chosen by the author."""

    PUBLIC = "public"
    RESTRICTED = "restricted"
    CONFIDENTIAL = "confidential"


class MessageStatus(str, Enum):
    """Lifecycle status of a message."""

    NEW = "new"
    IN_REVIEW = "in_review"
    ANSWERED = "answered"
    CLOSED = "closed"


class Sentiment(str, Enum):
    """Sentiment computed by the AI pipeline."""

    POSITIVE = "positive"
    NEUTRAL = "neutral"
    NEGATIVE = "negative"
