"""Message use cases (application layer)."""
from app.domain.entities.message import Message
from app.domain.enums import Confidentiality, MessageType, Priority
from app.domain.ports.repositories import MessageRepository


class MessageService:
    """Create and read employee messages."""

    def __init__(self, messages: MessageRepository) -> None:
        self._messages = messages

    def create(
        self,
        *,
        author_id: int | None,
        type: MessageType,
        title: str,
        body: str,
        priority: Priority = Priority.MEDIUM,
        confidentiality: Confidentiality = Confidentiality.PUBLIC,
        is_anonymous: bool = False,
    ) -> Message:
        message = Message(
            id=None,
            author_id=None if is_anonymous else author_id,
            type=type,
            title=title,
            body=body,
            priority=priority,
            confidentiality=confidentiality,
            is_anonymous=is_anonymous,
        )
        return self._messages.add(message)

    def get(self, message_id: int) -> Message | None:
        return self._messages.get_by_id(message_id)

    def list(self, limit: int = 50, offset: int = 0) -> list[Message]:
        return self._messages.list(limit=limit, offset=offset)
