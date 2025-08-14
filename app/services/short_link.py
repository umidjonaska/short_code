from app.core.base import BaseService
from app.core import exception
from app.repositories.short_link import LinkRepository
from app.utils.pagination import PageParams
from app.utils.short_link import generate_short_code
from typing import Optional

class LinkService(BaseService[LinkRepository]):
    async def get_all(self, page_params: Optional[PageParams] = None):
        return await self.repository.get_all(page_params)

    async def get_one(self, id: int):
        result = await self.repository.get_one(id)
        if not result:
            return exception.NotFoundResponse()
        return result

    async def create(self, original_link: str, user_id: int):
        short_code = generate_short_code()
        return await self.repository.create_url(user_id, original_link, short_code)


    async def resolve_short_code(self, short_code: str):
        return await self.repository.get_by_short_code(short_code)

    async def update(self, id: int, payload: dict):
        result = await self.repository.get_one(id)
        if not result:
            return exception.NotFoundResponse()
        await self.repository.update(id, payload.model_dump())
        return {"message": "Ma'lumot yangilandi"}

    # async def create(self, user_id: int, original_link: str, short_code: Optional[str] = None):
    #     """
    #     Short link qo'shish
    #     """
    #     if not short_code:
    #         short_code = generate_short_code()
    #     return await self.repository.create_url(user_id, original_link, short_code)

    async def delete(self, id: int):
        result = await self.repository.get_one(id)
        if not result:
            return exception.NotFoundResponse()

        await self.repository.delete(id)
        return {"message": "Ma'lumot o'chirildi"}
