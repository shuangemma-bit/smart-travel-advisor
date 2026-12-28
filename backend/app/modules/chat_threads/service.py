from uuid import UUID
from sqlalchemy.ext.asyncio import AsyncSession

from .models import ChatThread
from .repository import ChatThreadRepository

class ChatThreadService:

    def __init__(
            self,
            repository: ChatThreadRepository,
            session: AsyncSession
    ):
        self.repository = repository
        self.session = session

    async def create(self, user_id: int, title:str):

        async with self.session.begin():

            if not await self.repository.user_exists(user_id):
                return None

            thread = ChatThread(
                user_id = user_id,
                title = title
            )

            self.repository.add(thread)

            await self.session.flush()
            await self.session.refresh(thread)

        return thread

    #查询
    async def list_threads(self,user_id: int):

        return await self.repository.list_by_user(user_id)

    #修改
    async def rename(
            self,
            thread_id: UUID,
            user_id: int,
            title: str
    ):
        async with self.session.begin():
            thread = await self.repository.get_by_id(
                thread_id,user_id
            )

            if thread is None:
                return None

            thread.title = title

            await self.session.flush()
            await self.session.refresh()

        return thread