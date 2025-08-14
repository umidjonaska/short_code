from typing import Optional
from sqlalchemy.future import select
from sqlalchemy import insert, update, delete
from sqlalchemy.orm import selectinload

from app.models.short_link import Short_link
from app.models.users import Users
from app.core.base import BaseRepository
from app.utils.pagination import PageParams, pagination

class LinkRepository(BaseRepository):
    async def get_all(self, page_params: Optional[PageParams] = None):
        """
        Barcha short qilingan linklar
        """
        query = select(Short_link)

        if page_params:
            return await pagination(self.session, query, page_params)
        else:
            result = await self.session.execute(query)
            return result.scalars().all()

    async def get_one(self, id: int):
        """
            User id bo'yicha linklarni olish
        """
        query = select(Short_link).where(Short_link.id==id)
        result = await self.session.execute(query)
        return result.scalar_one_or_none()

    async def get_by_short_code(self, short_code: str):
        """
            Short_link bo'yicha qidiruv
        """
        query = select(Short_link).where(Short_link.short_code == short_code).options(selectinload(Short_link.owner))
        result = await self.session.execute(query)
        return result.scalar_one_or_none()

    async def create_url(self, user_id: int, original_link: str, short_code: str):
        url = Short_link(
            user_id=user_id,
            original_link=original_link,
            short_code=short_code
        )
        self.session.add(url)
        await self.session.commit()
        await self.session.refresh(url)
        return url

    async def update(self, id: int, payload: dict):
        """
            Linklarni yangilash
        """
        query = update(Short_link).where(Short_link.id==id).values(**payload)
        await self.session.execute(query)
        await self.session.commit()

    async def delete(self, id: int):
        """
            Linkni o'chirish
        """
        query = delete(Short_link).where(Short_link.id==id)
        await self.session.execute(query)
        await self.session.commit()