from sqlalchemy import String, Index
from sqlalchemy.orm import Mapped,mapped_column
from app.common.models import Base


class Activity(Base):
    __tablename__ = "activities"

    __table_args__ = (
        Index(
            "ix_activities_category_price",
            "category",
            "price_aud"
        ),
    )

    id: Mapped[int] =  mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(200))
    category: Mapped[str] = mapped_column(String(50))
    location: Mapped[str] = mapped_column(String(100))
    price_aud: Mapped[int]

    guide_file: Mapped[str | None] = mapped_column(
        String(255), nullable=True
    )