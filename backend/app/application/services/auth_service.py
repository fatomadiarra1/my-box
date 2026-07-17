"""Authentication use cases (application layer)."""
from app.core.security import (
    create_access_token,
    create_refresh_token,
    hash_password,
    verify_password,
)
from app.domain.entities.user import User
from app.domain.enums import Role
from app.domain.ports.repositories import UserRepository


class AuthError(Exception):
    """Raised for authentication/registration failures."""


class AuthService:
    """Orchestrates registration and login using a :class:`UserRepository`."""

    def __init__(self, users: UserRepository) -> None:
        self._users = users

    def register(
        self, email: str, full_name: str, password: str, role: Role = Role.EMPLOYEE
    ) -> User:
        if self._users.get_by_email(email):
            raise AuthError("Email already registered")
        user = User(
            id=None,
            email=email,
            full_name=full_name,
            role=role,
            hashed_password=hash_password(password),
        )
        return self._users.add(user)

    def authenticate(self, email: str, password: str) -> User:
        user = self._users.get_by_email(email)
        if not user or not verify_password(password, user.hashed_password):
            raise AuthError("Invalid credentials")
        if not user.is_active:
            raise AuthError("Inactive account")
        return user

    def issue_tokens(self, user: User) -> dict[str, str]:
        claims = {"role": user.role.value, "email": user.email}
        return {
            "access_token": create_access_token(str(user.id), **claims),
            "refresh_token": create_refresh_token(str(user.id), **claims),
            "token_type": "bearer",
        }
