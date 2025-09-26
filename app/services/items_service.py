from typing import List

from fastapi import HTTPException, status
from sqlmodel import Session, select

from ..models import Item, ItemCreate, ItemRead, ItemUpdate, User


class ItemsService:
    """Business logic to manage wardrobe items."""

    def __init__(self, session: Session) -> None:
        self.session = session

    def _to_read_model(self, item: Item) -> ItemRead:
        return ItemRead(**item.dict())

    def _assert_owner(self, item: Item, owner: User) -> Item:
        if item.owner_id != owner.id:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Item not found",
            )
        return item

    def list_items(self, owner: User) -> List[ItemRead]:
        statement = select(Item).where(Item.owner_id == owner.id)
        items = self.session.exec(statement).all()
        return [self._to_read_model(item) for item in items]

    def get_item(self, item_id: int, owner: User) -> Item:
        item = self.session.get(Item, item_id)
        if item is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Item not found",
            )
        return self._assert_owner(item, owner)

    def create_item(self, item_in: ItemCreate, owner: User) -> ItemRead:
        item = Item(**item_in.dict(), owner_id=owner.id)
        self.session.add(item)
        self.session.commit()
        self.session.refresh(item)
        return self._to_read_model(item)

    def update_item(self, item_id: int, item_in: ItemUpdate, owner: User) -> ItemRead:
        item = self.get_item(item_id, owner)
        for key, value in item_in.dict(exclude_unset=True).items():
            setattr(item, key, value)
        self.session.add(item)
        self.session.commit()
        self.session.refresh(item)
        return self._to_read_model(item)

    def delete_item(self, item_id: int, owner: User) -> None:
        item = self.get_item(item_id, owner)
        self.session.delete(item)
        self.session.commit()
