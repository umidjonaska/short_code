from app.schemas.short_link import Link

from pydantic import BaseModel
from datetime import datetime
from typing import Optional, List
from enum import Enum

class UserStatus(str, Enum):
    Active = "aktiv"
    Deleted = "deleted"
    Stopped = "stopped"

class UserRole(str, Enum):
    Admin = "admin"
    User = "user"

class UserPayload(BaseModel):

    username: str
    first_name: Optional[str]
    last_name: Optional[str]
    role: UserRole = "admin"
    status: UserStatus = "aktiv"

class UsersResponse(UserPayload):

    id: int
    create_at: datetime
    update_at: datetime
    links: List[Link] = []

    model_config = {
        "from_attributes": True
    }