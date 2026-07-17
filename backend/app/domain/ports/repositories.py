"""Repository ports (interfaces) for the domain layer.

These abstract contracts let the application layer stay independent from any
concrete persistence technology (hexagonal architecture / ports & adapters).
"""
from abc import ABC, abstractmethod

from app.domain.entities.message import Message
from app.domain.entities.user import User


class UserRepository(ABC):
    """Persistence contract for :class:`User` aggregates."""

    @abstractmethod
    def get_by_email(self, email: str) -> User | None:
        ...

    @abstractmethod
    def get_by_id(self, user_id: int) -> User | None:
        ...

    @abstractmethod
    def add(self, user: User) -> User:
        ...


class MessageRepository(ABC):
    """Persistence contract for :class:`Message` aggregates."""

    @abstractmethod
    def add(self, message: Message) -> Message:
        ...

    @abstractmethod
    def get_by_id(self, message_id: int) -> Message | None:
        ...

    @abstractmethod
    def list(self, limit: int = 50, offset: int = 0) -> list[Message]:
        ...
