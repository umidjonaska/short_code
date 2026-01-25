from typing import Optional
from app.core.base import BaseService
from app.repositories.users import UserRepository
from app.schemas.users import UserCreate
from app.utils.pagination import PageParams
from app.core.exception import NotFoundResponse, ConflictException
from app.auth.service import get_password_hash  # <--- password hash uchun

class UserService(BaseService[UserRepository]):

    async def get_all(self, page_params: Optional[PageParams] = None):
        return await self.repository.get_all(page_params)

    async def get_one(self, user_id: int):
        user = await self.repository.get_one(user_id)
        if not user:
            raise NotFoundResponse("User not found")
        return user

    async def create(self, payload: UserCreate):
        exists = await self.repository.get_by_username(payload.username)
        if exists:
            raise ConflictException("Username already exists")

        payload_dict = payload.model_dump()
        payload_dict["password_hash"] = await get_password_hash(payload.password)
        payload_dict.pop("password")

        user = await self.repository.create(payload_dict)
        return user
