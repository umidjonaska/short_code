from datetime import datetime
from typing import Optional
from pydantic import BaseModel


class Refresh(BaseModel):
    token: str


class UserResponse(BaseModel):
    id: int
    username: str
    role: Optional[str] = None

    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None

    model_config = {"from_attributes": True}


class TokenResponse(BaseModel):
    user: UserResponse
    role: str
    token_type: str
    access_token: str
    refresh_token: str


class TokenData(BaseModel):
    username: Optional[str] = None
