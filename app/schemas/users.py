from pydantic import BaseModel
from datetime import datetime
from typing import List
from enum import Enum
from app.schemas.short_link import ShortLinkResponse


class UserStatus(str, Enum):
    Active = "aktiv"
    Deleted = "deleted"
    Stopped = "stopped"


class UserRole(str, Enum):
    Admin = "admin"
    User = "user"


class UserCreate(BaseModel):
    username: str
    password: str
    role: UserRole = UserRole.Admin
    status: UserStatus = UserStatus.Active


class UserResponse(BaseModel):
    id: int
    username: str
    role: UserRole
    status: UserStatus
    created_at: datetime
    updated_at: datetime
    links: List[ShortLinkResponse] = []

    model_config = {"from_attributes": True}
