from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class LinkCreate(BaseModel):
    original_link: str
    user_id: int

class Link(BaseModel):
    id: int
    short_code: str
    original_link: str
    create_at: datetime
    update_at: Optional[datetime] = None

    model_config = {
        "from_attributes": True  # SQLAlchemy modeldan avtomatik convert qilish uchun
    }
