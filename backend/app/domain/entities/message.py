"""Message domain entity (framework-agnostic)."""
from dataclasses import dataclass, field
from datetime import datetime

from app.domain.enums import (
    Confidentiality,
    MessageStatus,
    MessageType,
    Priority,
    Sentiment,
)


@dataclass
class Message:
    """An employee message (complaint, idea, incident, ...)."""

    id: int | None
    author_id: int | None
    type: MessageType
    title: str
    body: str
    priority: Priority = Priority.MEDIUM
    confidentiality: Confidentiality = Confidentiality.PUBLIC
    is_anonymous: bool = False
    status: MessageStatus = MessageStatus.NEW
    sentiment: Sentiment | None = None
    created_at: datetime | None = None
    attachments: list[str] = field(default_factory=list)
