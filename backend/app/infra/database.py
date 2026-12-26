#连接 PostgreSQL 数据库，
# 并为每次数据库操作提供一个异步 Session（会话）

from  sqlalchemy import  URL
from sqlalchemy.ext.asyncio import (
    create_async_engine,
    async_sessionmaker,
    AsyncSession
)

from app.core.config import settings

DATABASE_URL = URL.create(
    drivername="postgresql+asyncpg",
    username=settings.db_user,
    password=settings.db_password,
    host=settings.db_host,
    port=settings.db_port,
    database=settings.db_name
)

engine = create_async_engine(
    DATABASE_URL,
    pool_pre_ping = True
)

AsyncSessionFactory = async_sessionmaker(
    bind=engine,
    expire_on_commit=False
)


async def get_session():

    async with AsyncSessionFactory() as session:
        yield session