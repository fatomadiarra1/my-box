"""In-memory repository adapters used for tests and local prototyping."""
from itertools import count

from app.domain.entities.message import Message
from app.domain.entities.user import User
from app.domain.ports.repositories import MessageRepository, UserRepository


class InMemoryUserRepository(UserRepository):
    """Non-persistent user repository."""

    def __init__(self) -> None:
        self._items: dict[int, User] = {}
        self._ids = count(1)

    def get_by_email(self, email: str) -> User | None:
        return next((u for u in self._items.values() if u.email == email), None)

    def get_by_id(self, user_id: int) -> User | None:
        return self._items.get(user_id)

    def add(self, user: User) -> User:
        user.id = next(self._ids)
        self._items[user.id] = user
        return user


class InMemoryMessageRepository(MessageRepository):
    """Non-persistent message repository."""

    def __init__(self) -> None:
        self._items: dict[int, Message] = {}
        self._ids = count(1)

    def add(self, message: Message) -> Message:
        message.id = next(self._ids)
        self._items[message.id] = message
        return message

    def get_by_id(self, message_id: int) -> Message | None:
        return self._items.get(message_id)

    def list(self, limit: int = 50, offset: int = 0) -> list[Message]:
        items = sorted(self._items.values(), key=lambda m: m.id or 0, reverse=True)
        return items[offset : offset + limit]
