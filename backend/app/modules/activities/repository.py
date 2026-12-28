#数据查询

from .data import activities
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from .models import Activity

class ActivityRepository:

    def __init__(self, session:AsyncSession):
        self.session = session

    async def list_activities(
        self,
        category,
        max_price,
        skip,
        limit
    ):

        stmt = select(Activity)

        if category:
            stmt = stmt.where(
                Activity.category == category
            )

        if max_price is not None:
            stmt = stmt.where(
                Activity.price_aud <= max_price
            )

        stmt = stmt.order_by(Activity.id)
        stmt = stmt.offset(skip).limit(limit)

        result = await self.session.scalar(stmt)

        return  result.all()

        #跳过前skip条，取后面skip+limit条。
        return result[skip:skip + limit]

    async def get_by_id(self, activity_id: int):

        return await self.session.get(
            Activity, activity_id
        )

    async def get_categories(self):

        #distinct()去重
        stmt = (
            select(Activity.category).distinct().order_by(Activity.category)
        )

        result = await self.session.scalar(stmt)
        return result.all()