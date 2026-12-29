#批量新增数据

import asyncio
from sqlalchemy import select

from app.infra.database import (
    AsyncSessionFactory,
    engine
)
from app.modules.activities.data import activities
from app.modules.activities.models import Activity

async def main():
    async with AsyncSessionFactory.begin() as session:
        names = set(
            (
                await session.scalars(
                    select(Activity.name)
                )
            ).all()
        )

        activities = [
            Activity(
                name="Clovelly Snorkeling",
                category="snorkeling",
                location="Sydney",
                price_aud=20
            ),
            Activity(
                name="Royal National Park Hiking",
                category="hiking",
                location="Sydney",
                price_aud=60
            ),
            Activity(
                name="Maroubra Surfing",
                category="surfing",
                location="Sydney",
                price_aud=80
            )
        ]

        session.add_all([
            activity for activity in activities
            if activity.name not in names
        ])

    await engine.dispose()

if __name__ =="__main__":
    asyncio.run(main())
    print("ok")
