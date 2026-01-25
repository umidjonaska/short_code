from datetime import datetime
from typing import Optional
from pydantic import BaseModel, HttpUrl, root_validator

from app.core.config import config


class ShortLinkCreate(BaseModel):
    original_link: HttpUrl


class ShortLinkUpdate(BaseModel):
    original_link: Optional[HttpUrl] = None
    is_active: Optional[bool] = None


class ShortLinkResponse(BaseModel):
    id: int
    short_code: str
    original_link: HttpUrl
    created_at: datetime
    updated_at: Optional[datetime] = None

    @property
    def short_link(self) -> str:
        return f"{config.app.app_url}/r/{self.short_code}"

    model_config = {"from_attributes": True}
