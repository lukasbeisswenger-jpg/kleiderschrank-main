from typing import List

from fastapi import APIRouter, Depends, status
from sqlmodel import Session

from ..auth.dependencies import get_current_active_user
from ..models import ItemCreate, ItemRead, ItemUpdate, User
from ..repo.db import get_session
from ..services.items_service import ItemsService

router = APIRouter(prefix="/items", tags=["items"])


@router.get("/", response_model=List[ItemRead])
def list_items(
    session: Session = Depends(get_session),
    current_user: User = Depends(get_current_active_user),
) -> List[ItemRead]:
    return ItemsService(session).list_items(current_user)


@router.get("/{item_id}", response_model=ItemRead)
def get_item(
    item_id: int,
    session: Session = Depends(get_session),
    current_user: User = Depends(get_current_active_user),
) -> ItemRead:
    item = ItemsService(session).get_item(item_id, current_user)
    return ItemRead(**item.dict())


@router.post("/", response_model=ItemRead, status_code=status.HTTP_201_CREATED)
def create_item(
    item_in: ItemCreate,
    session: Session = Depends(get_session),
    current_user: User = Depends(get_current_active_user),
) -> ItemRead:
    return ItemsService(session).create_item(item_in, current_user)


@router.put("/{item_id}", response_model=ItemRead)
def update_item(
    item_id: int,
    item_in: ItemUpdate,
    session: Session = Depends(get_session),
    current_user: User = Depends(get_current_active_user),
) -> ItemRead:
    return ItemsService(session).update_item(item_id, item_in, current_user)


@router.delete("/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_item(
    item_id: int,
    session: Session = Depends(get_session),
    current_user: User = Depends(get_current_active_user),
) -> None:
    ItemsService(session).delete_item(item_id, current_user)
