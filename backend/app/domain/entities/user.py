"""User domain entity (framework-agnostic)."""
from dataclasses import dataclass

from app.domain.enums import Role


@dataclass
class User:
    """A platform user, independent of any persistence concern."""

    id: int | None
    email: str
    full_name: str
    role: Role
    hashed_password: str
    is_active: bool = True
