import asyncio

from sqlalchemy import select

from app.common.models import Base
from app.infra.database import engine, AsyncSessionFactory

from app.modules.activities.models import Activity
from app.modules.activities.data import activities
from app.modules.users.models import User
from app.modules.chat_threads.models import ChatThread


async def main():

    async with engine.begin() as conn:
        print(Base.metadata.tables.keys())
        await conn.run_sync(Base.metadata.create_all)
        print(engine.url.render_as_string(hide_password=True))

    async with AsyncSessionFactory.begin() as session:

        result = await session.scalar(
            select(Activity.id).limit(1)
        )

        if result is None:

            for item in activities:

                activity = Activity(
                    name=item["name"],
                    category=item["category"],
                    location=item["location"],
                    price_aud=item["price_aud"]
                )

                session.add(activity)

    await engine.dispose()


asyncio.run(main())