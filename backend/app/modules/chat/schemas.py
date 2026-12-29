#定义用户提交的数据和 AI 返回的数据。

from uuid import UUID
from pydantic import BaseModel, Field, ConfigDict

class ChatRequest(BaseModel):
    model_config = ConfigDict(
        str_strip_whitespace=True
    )

    thread_id: UUID

    message: str = Field(
        min_length=1,
        max_length=2000
    )


class ChatResponse(BaseModel):

    thread_id: UUID
    answer: str