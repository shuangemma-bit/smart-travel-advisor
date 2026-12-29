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

class Chat