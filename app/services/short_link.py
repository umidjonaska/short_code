from typing import Optional

from app.core.base import BaseService
from app.repositories.short_link import LinkRepository
from app.utils.pagination import PageParams
from app.utils.short_link import generate_short_code
from app.schemas.short_link import ShortLinkCreate, ShortLinkUpdate
from app.core.exception import NotFoundResponse, ForbiddenException


class LinkService(BaseService[LinkRepository]):

    async def get_all(self, page_params: PageParams = None):
        return await self.repository.get_all(page_params)
    
    async def get_one(self, link_id: int):
        return await self.repository.get_one(link_id)

    async def create(self, payload: ShortLinkCreate, user_id: int):
        while True:
            short_code = generate_short_code()
            if not await self.repository.get_by_short_code(short_code):
                break

        return await self.repository.create_url(
            user_id=user_id,
            original_link=str(payload.original_link),
            short_code=short_code
        )

    async def update(self, link_id: int, payload: ShortLinkUpdate, user_id: int):
        link = await self.repository.get_one(link_id)
        if not link:
            raise NotFoundResponse("Short link not found")

        if link.user_id != user_id:
            raise ForbiddenException("You cannot edit this link")

        return await self.repository.update(
            link_id,
            payload.model_dump(exclude_unset=True)
        )

    async def delete(self, link_id: int, user_id: int):
        link = await self.repository.get_one(link_id)
        if not link:
            raise NotFoundResponse("Short link not found")

        if link.user_id != user_id:
            raise ForbiddenException("You cannot delete this link")

        await self.repository.delete(link_id)

    async def resolve_short_code(self, short_code: str):
        return await self.repository.get_by_short_code(short_code)


