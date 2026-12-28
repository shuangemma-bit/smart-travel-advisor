#操作数据库
from unittest import result
from uuid import UUID
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from .models import ChatThread
from app.modules.users.models import User

class ChatThreadRepository:

    def __init__(self, session: AsyncSession):
        self.session = session

    #检查用户是否存在
    async def user_exists(self, user_id: int):
        user = await self.session.get(User,user_id)
        return user is not None

    #新增
    def add(self,thread: ChatThread):
        self.session.add(thread)

    #查询全部会话
    async def list_by_user(self, user_id:int):

        result = await self.session.scalars(
            select(ChatThread)
            .where(ChatThread.user_id ==user_id)
            .order_by(ChatThread.updated_at.desc())
        )
        return result.all()

    #查询指定用户的指定会话
    async def get_by_id(
            self,
            thread_id: UUID,
            user_id: int
                        ):

        return await self.session.scalar(
            select(ChatThread).where(
                ChatThread.id == thread_id,
                ChatThread.user_id == user_id
            )
        )

    #删除
    async def delete(self, thread: ChatThread):

        await self.session.delete(thread)