"""Pytest fixtures wiring the app with in-memory repositories (no DB needed)."""
import pytest
from fastapi.testclient import TestClient

from app.api.deps import get_auth_service, get_message_service
from app.application.services.auth_service import AuthService
from app.application.services.message_service import MessageService
from app.infrastructure.db.repositories.in_memory import (
    InMemoryMessageRepository,
    InMemoryUserRepository,
)
from app.main import create_app


@pytest.fixture
def user_repo() -> InMemoryUserRepository:
    return InMemoryUserRepository()


@pytest.fixture
def message_repo() -> InMemoryMessageRepository:
    return InMemoryMessageRepository()


@pytest.fixture
def client(user_repo, message_repo) -> TestClient:
    app = create_app()
    auth_service = AuthService(user_repo)
    message_service = MessageService(message_repo)

    app.dependency_overrides[get_auth_service] = lambda: auth_service
    app.dependency_overrides[get_message_service] = lambda: message_service

    return TestClient(app)


@pytest.fixture
def auth_service(user_repo) -> AuthService:
    return AuthService(user_repo)
