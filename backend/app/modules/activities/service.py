#业务逻辑

from .repository import ActivityRepository


class ActivityService:

    def __init__(self, repository: ActivityRepository):
        self.repository = repository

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
        return await self.repository.list_activities(
            category = category,
            max_price = max_price,
            skip= skip,
            limit =limit,
            location=location,
            min_price=min_price,
            sort=sort
        )

    async def get_activity(self, activity_id: int):

        return await self.repository.get_by_id(
            activity_id
        )

    async def get_categories(self):

        return await self.repository.get_categories()