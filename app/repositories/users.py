from sqlalchemy import insert, update, delete
from sqlalchemy.future import select
from sqlalchemy.orm import selectinload
from typing import Optional

from app.models.users import Users
from app.schemas.users import UserPayload
from app.core.base import BaseRepository
from app.utils.pagination import PageParams, pagination

class UserRepository(BaseRepository):
    async def get_all(self, page_params: Optional[PageParams] = None):
        """
            Users haqida barcha ma'lumotlar
        """
        query = select(Users)

        if page_params:
            return await pagination(self.session, query, page_params)
        else:
            result = await self.session.execute(query)
            return result.scalars().all()

    async def get_one(self, user_id:int):
        """
            Id bo'yicha user ma'lumoti
        """
        query = select(Users).options(selectinload(Users.links)).where(Users.id == user_id)
        result = await self.session.execute(query)
        return result.scalar_one_or_none()

    async def create(self, payload: dict, flush: bool = False, commit: bool = True) -> int | bool:
        query = insert(Users).values(payload)
        exc = await self.session.execute(query)

        if flush:
            await self.session.flush()
            pk = exc.inserted_primary_key
            return pk[0] if pk else False
        elif commit:
            await self.session.commit()
            return True

        return False
