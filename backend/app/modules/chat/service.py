from langchain_core.messages import (
    SystemMessage,
    HumanMessage
)

from app.core.llm import model
from app.infra.database import AsyncSessionFactory
from app.modules.chat_threads.repository import (
    ChatThreadRepository
)

from .schemas import ChatRequest, ChatResponse

class ChatService:

    async def chat(
            self,
            user_id:int,
            request: ChatRequest
    ):
        #检查用户是否属于当前用户
        async with AsyncSessionFactory() as session:

            repository = ChatThreadRepository(session)

            thread = await repository.get_by_id(
                request.thread_id,
                user_id
            )

            if thread is None:
                return None

        #2.构建消息
        messages = [
            SystemMessage(
                content="你是一名专业的旅游顾问。"
                        "不要编造实时天气、价格和交通信息。"
            ),
            HumanMessage(
                content=request.message
            )
        ]

        #3.异步调用大模型
        response = await model.invoke(messages)

        return ChatResponse(
            thread_id=request.thread_id,
            answer=response.content
        )
