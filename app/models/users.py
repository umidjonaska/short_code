from sqlalchemy import String, Integer, DateTime
from sqlalchemy.orm import Mapped, mapped_column, relationship

from datetime import date, datetime

from app.database.database import Base

class Users(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    username: Mapped[str] = mapped_column(String(32), unique=True, nullable=False)
    first_name: Mapped[str] = mapped_column(String(32))
    last_name: Mapped[str] = mapped_column(String(32))
    status: Mapped[str] = mapped_column(String(75), default="admin")
    role: Mapped[str] = mapped_column(String(75), default="aktiv")
    create_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.now())
    update_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.now())

    # Relationship
    links = relationship("Short_link", back_populates="owner", lazy="selectin")