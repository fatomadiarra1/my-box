"""SQLAlchemy adapters implementing the domain repository ports."""
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.domain.entities.message import Message
from app.domain.entities.user import User
from app.domain.ports.repositories import MessageRepository, UserRepository
from app.infrastructure.db.models.orm import MessageModel, UserModel


def _to_user(model: UserModel) -> User:
    return User(
        id=model.id,
        email=model.email,
        full_name=model.full_name,
        role=model.role,
        hashed_password=model.hashed_password,
        is_active=model.is_active,
    )


def _to_message(model: MessageModel) -> Message:
    return Message(
        id=model.id,
        author_id=model.author_id,
        type=model.type,
        title=model.title,
        body=model.body,
        priority=model.priority,
        confidentiality=model.confidentiality,
        is_anonymous=model.is_anonymous,
        status=model.status,
        sentiment=model.sentiment,
        created_at=model.created_at,
    )


class SqlAlchemyUserRepository(UserRepository):
    """User repository backed by SQLAlchemy."""

    def __init__(self, session: Session) -> None:
        self._session = session

    def get_by_email(self, email: str) -> User | None:
        model = self._session.scalar(select(UserModel).where(UserModel.email == email))
        return _to_user(model) if model else None

    def get_by_id(self, user_id: int) -> User | None:
        model = self._session.get(UserModel, user_id)
        return _to_user(model) if model else None

    def add(self, user: User) -> User:
        model = UserModel(
            email=user.email,
            full_name=user.full_name,
            role=user.role,
            hashed_password=user.hashed_password,
            is_active=user.is_active,
        )
        self._session.add(model)
        self._session.commit()
        self._session.refresh(model)
        return _to_user(model)


class SqlAlchemyMessageRepository(MessageRepository):
    """Message repository backed by SQLAlchemy."""

    def __init__(self, session: Session) -> None:
        self._session = session

    def add(self, message: Message) -> Message:
        model = MessageModel(
            author_id=message.author_id,
            type=message.type,
            title=message.title,
            body=message.body,
            priority=message.priority,
            confidentiality=message.confidentiality,
            is_anonymous=message.is_anonymous,
            status=message.status,
            sentiment=message.sentiment,
        )
        self._session.add(model)
        self._session.commit()
        self._session.refresh(model)
        return _to_message(model)

    def get_by_id(self, message_id: int) -> Message | None:
        model = self._session.get(MessageModel, message_id)
        return _to_message(model) if model else None

    def list(self, limit: int = 50, offset: int = 0) -> list[Message]:
        stmt = select(MessageModel).order_by(MessageModel.created_at.desc()).limit(limit).offset(
            offset
        )
        return [_to_message(m) for m in self._session.scalars(stmt).all()]
