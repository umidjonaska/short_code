from app.core.base import BaseService
from app.core import exception

from app.repositories.users import UserRepository
from app.schemas.users import UserPayload
from app.utils.pagination import PageParams

from typing import Optional

class UserService(BaseService[UserRepository]):
    async def get_all(self, page_params: Optional[PageParams] = None):
        return await self.repository.get_all(page_params)

    async def get_one(self, user_id: int):
        result = await self.repository.get_one(user_id)
        if not result:
            return exception.NotFoundResponse()
        return result

    async def create(self, payload: UserPayload):
        await self.repository.create(payload.model_dump())
        return exception.CreatedResponse()