from typing import Optional

from fastapi import HTTPException, status
from sqlmodel import Session, select

from ..auth.security import get_password_hash
from ..models import User, UserCreate, UserRead


class UsersService:
    """Encapsulate persistence logic for user accounts."""

    def __init__(self, session: Session) -> None:
        self.session = session

    def get_by_username(self, username: str) -> Optional[User]:
        statement = select(User).where(User.username == username)
        return self.session.exec(statement).first()

    def create_user(self, user_in: UserCreate) -> UserRead:
        existing = self.get_by_username(user_in.username)
        if existing:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Username already registered",
            )
        user = User(
            username=user_in.username,
            hashed_password=get_password_hash(user_in.password),
        )
        self.session.add(user)
        self.session.commit()
        self.session.refresh(user)
        return UserRead(**user.dict(exclude={"hashed_password"}))

    def ensure_seed_user(self, username: str, password: str) -> None:
        if self.get_by_username(username):
            return
        user = User(
            username=username,
            hashed_password=get_password_hash(password),
        )
        self.session.add(user)
        self.session.commit()
