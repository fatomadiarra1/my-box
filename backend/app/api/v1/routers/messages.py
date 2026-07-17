"""Message endpoints: create and list employee messages."""
from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Query, status

from app.api.deps import get_current_user, get_message_service, require_roles
from app.api.v1.schemas import MessageCreate, MessageResponse
from app.application.services.message_service import MessageService
from app.domain.entities.message import Message
from app.domain.entities.user import User
from app.domain.enums import Role

router = APIRouter(prefix="/messages", tags=["messages"])


@router.post("", response_model=MessageResponse, status_code=status.HTTP_201_CREATED)
def create_message(
    payload: MessageCreate,
    service: Annotated[MessageService, Depends(get_message_service)],
    current_user: Annotated[User, Depends(get_current_user)],
) -> Message:
    return service.create(
        author_id=current_user.id,
        type=payload.type,
        title=payload.title,
        body=payload.body,
        priority=payload.priority,
        confidentiality=payload.confidentiality,
        is_anonymous=payload.is_anonymous,
    )


@router.get(
    "",
    response_model=list[MessageResponse],
    dependencies=[Depends(require_roles(Role.HR, Role.MANAGER, Role.EXECUTIVE, Role.AUDITOR))],
)
def list_messages(
    service: Annotated[MessageService, Depends(get_message_service)],
    limit: int = Query(50, ge=1, le=200),
    offset: int = Query(0, ge=0),
) -> list[Message]:
    return service.list(limit=limit, offset=offset)


@router.get("/{message_id}", response_model=MessageResponse)
def get_message(
    message_id: int,
    service: Annotated[MessageService, Depends(get_message_service)],
    current_user: Annotated[User, Depends(get_current_user)],
) -> Message:
    message = service.get(message_id)
    if message is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Message not found")
    return message
