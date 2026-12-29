from uuid import UUID, uuid4
from datetime import datetime
from sqlalchemy import String, ForeignKey, DateTime, func,Index
from sqlalchemy.orm import Mapped, mapped_column
from app.common.models import Base

class ChatThread(Base):
    __tablename__ = "chat_threads"

    __table_args__ = (
        Index(
            "ix_chat_threads_user_updated",
            "user_id",
            "updated_at"
        ),
    )

    id: Mapped[UUID] = mapped_column(
        primary_key=True,
        default=uuid4
    )

    user_id: Mapped[int] = mapped_column(
        ForeignKey("users.id")
    )

    title: Mapped[str] = mapped_column(String(200))

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now()
    )

    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate= func.now()
    )