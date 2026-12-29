#数据查询
from .data import activities
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession, result
from .models import Activity

class ActivityRepository:

    def __init__(self, session:AsyncSession):
        self.session = session

    async def list_activities(
        self,
        category,
        max_price,
        skip,
        limit,
        location=None,
        min_price=None,
            sort="id"
    ):

        #保存查询条件
        conditions= []

        if category:
            conditions.append(
                Activity.category == category
            )

        if location:
            conditions.append(
                Activity.location == location
            )

        if min_price is not None:
            conditions.append(
                Activity.price_aud >=min_price
            )

        if max_price is not None:
            conditions.append(
                Activity.price_aud <=max_price
            )

        stmt = select(Activity).where(*conditions)

        if sort == "price_asc":
            stmt = stmt.order_by(
                Activity.price_aud.asc(),
        Activity.id.asc()
            )
        elif sort == "price_desc":
            stmt = stmt.order_by(
                Activity.price_aud.desc(),
                Activity.id.asc()
            )
        else:
            stmt = stmt.order_by(Activity.id)

        stmt = stmt.offset(skip).limit(limit)

        result = await self.session.scalar(stmt)

        return result.all()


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