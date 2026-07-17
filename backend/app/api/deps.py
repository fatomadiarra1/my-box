"""FastAPI dependencies: DB session, service wiring, auth and RBAC."""
from collections.abc import Callable
from typing import Annotated

import jwt
from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session

from app.application.services.auth_service import AuthService
from app.application.services.message_service import MessageService
from app.core.config import get_settings
from app.core.security import ACCESS_TOKEN, decode_token
from app.domain.entities.user import User
from app.domain.enums import Role
from app.infrastructure.db.base import get_db
from app.infrastructure.db.repositories.sqlalchemy_repositories import (
    SqlAlchemyMessageRepository,
    SqlAlchemyUserRepository,
)

oauth2_scheme = OAuth2PasswordBearer(tokenUrl=f"{get_settings().api_v1_prefix}/auth/login")


def get_auth_service(db: Annotated[Session, Depends(get_db)]) -> AuthService:
    return AuthService(SqlAlchemyUserRepository(db))


def get_message_service(db: Annotated[Session, Depends(get_db)]) -> MessageService:
    return MessageService(SqlAlchemyMessageRepository(db))


def get_current_user(
    token: Annotated[str, Depends(oauth2_scheme)],
    db: Annotated[Session, Depends(get_db)],
) -> User:
    credentials_error = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    try:
        payload = decode_token(token)
        if payload.get("type") != ACCESS_TOKEN:
            raise credentials_error
        user_id = int(payload["sub"])
    except (jwt.PyJWTError, KeyError, ValueError) as exc:
        raise credentials_error from exc

    user = SqlAlchemyUserRepository(db).get_by_id(user_id)
    if user is None:
        raise credentials_error
    return user


def require_roles(*roles: Role) -> Callable[[User], User]:
    """Return a dependency enforcing that the current user has one of ``roles``."""

    def checker(user: Annotated[User, Depends(get_current_user)]) -> User:
        if user.role not in roles and user.role is not Role.SUPER_ADMIN:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Insufficient permissions",
            )
        return user

    return checker
