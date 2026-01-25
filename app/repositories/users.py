from sqlalchemy.future import select
from sqlalchemy.orm import selectinload
from typing import Optional

from app.models.users import User
from app.schemas.users import UserStatus
from app.core.base import BaseRepository
from app.utils.pagination import PageParams, pagination


class UserRepository(BaseRepository):

    async def get_by_username(self, username: str) -> User | None:
        result = await self.session.execute(
            select(User).where(User.username == username)
        )
        return result.scalar_one_or_none()

    async def get_all(self, page_params=None):
        query = select(User).options(selectinload(User.links))
        return await pagination(self.session, query, page_params)

    async def get_one(self, user_id: int) -> User | None:
        result = await self.session.execute(
            select(User)
            .options(selectinload(User.links))
            .where(User.id == user_id)
        )
        return result.scalar_one_or_none()

    async def create(self, payload: dict) -> User:
        user = User(**payload)
        self.session.add(user)
        await self.session.commit()
        await self.session.refresh(user)
        return user

    async def delete(self, user_id: int) -> bool:
        user = await self.get_one(user_id)
        if not user:
            return False

        user.status = UserStatus.Deleted
        await self.session.commit()
        return True
