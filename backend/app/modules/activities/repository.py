#数据查询

from .data import activities


class ActivityRepository:

    async def list_activities(
        self,
        category: str | None,
        max_price: int | None,
        skip: int,
        limit: int
    ):

        result = activities

        if category:
            result = [
                item for item in result
                if item["category"] == category
            ]

        if max_price is not None:
            result = [
                item for item in result
                if item["price_aud"] <= max_price
            ]

        #跳过前skip条，取后面skip+limit条。
        return result[skip:skip + limit]

    async def get_by_id(self, activity_id: int):

        for item in activities:
            if item["id"] == activity_id:
                return item

    async def get_categories(self):

        return sorted(
            {
                item["category"] for item in activities
            }
        )


        return None