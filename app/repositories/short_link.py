from typing import Optional
from sqlalchemy.future import select
from sqlalchemy.orm import selectinload

from app.models.short_link import ShortLink
from app.core.base import BaseRepository
from app.utils.pagination import PageParams, pagination


class LinkRepository(BaseRepository):

    async def get_all(self, page_params=None):
        query = select(ShortLink).where(ShortLink.is_active.is_(True))
        return await pagination(self.session, query, page_params)

    async def get_one(self, link_id: int) -> ShortLink | None:
        result = await self.session.execute(
            select(ShortLink)
            .where(
                ShortLink.id == link_id,
                ShortLink.is_active.is_(True)
            )
        )
        return result.scalar_one_or_none()

    async def get_by_short_code(self, short_code: str) -> ShortLink | None:
        result = await self.session.execute(
            select(ShortLink)
            .where(
                ShortLink.short_code == short_code,
                ShortLink.is_active.is_(True)
            )
        )
        return result.scalar_one_or_none()

    async def create_url(self, user_id: int, original_link: str, short_code: str):
        obj = ShortLink(
            user_id=user_id,
            original_link=original_link,
            short_code=short_code
        )
        self.session.add(obj)
        await self.session.commit()
        await self.session.refresh(obj)
        return obj

    async def update(self, link_id: int, payload: dict):
        obj = await self.get_one(link_id)
        if not obj:
            return None

        if "original_link" in payload:
            obj.original_link = payload["original_link"]

        await self.session.commit()
        await self.session.refresh(obj)
        return obj

    async def delete(self, link_id: int) -> bool:
        obj = await self.get_one(link_id)
        if not obj:
            return False

        obj.is_active = False
        await self.session.commit()
        return True

