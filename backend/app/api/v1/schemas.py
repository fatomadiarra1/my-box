"""Pydantic request/response schemas for the v1 API."""
from datetime import datetime

from pydantic import BaseModel, ConfigDict, EmailStr, Field

from app.domain.enums import (
    Confidentiality,
    MessageStatus,
    MessageType,
    Priority,
    Role,
    Sentiment,
)


class RegisterRequest(BaseModel):
    email: EmailStr
    full_name: str = Field(min_length=1, max_length=255)
    password: str = Field(min_length=8, max_length=128)
    role: Role = Role.EMPLOYEE


class LoginRequest(BaseModel):
    email: EmailStr
    password: str


class TokenResponse(BaseModel):
    access_token: str
    refresh_token: str
    token_type: str = "bearer"


class UserResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    email: EmailStr
    full_name: str
    role: Role
    is_active: bool


class MessageCreate(BaseModel):
    type: MessageType
    title: str = Field(min_length=1, max_length=255)
    body: str = Field(min_length=1)
    priority: Priority = Priority.MEDIUM
    confidentiality: Confidentiality = Confidentiality.PUBLIC
    is_anonymous: bool = False


class MessageResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    author_id: int | None
    type: MessageType
    title: str
    body: str
    priority: Priority
    confidentiality: Confidentiality
    is_anonymous: bool
    status: MessageStatus
    sentiment: Sentiment | None = None
    created_at: datetime | None = None
