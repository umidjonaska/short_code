from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

#Repositories
from app.repositories.users import UserRepository
from app.repositories.short_link import LinkRepository

#Servises
from app.services.users import UserService
from app.services.short_link import LinkService

#Database
from app.database.database import get_db

#Short_link
def link_service_dp(db: AsyncSession = Depends(get_db)) -> LinkService:
    return LinkService(repository=LinkRepository(session=db))
#Users
def users_service_dp(db: AsyncSession = Depends(get_db)) -> UserService:
    return UserService(repository=UserRepository(session=db))