#数据校验

from datetime import datetime
from uuid import UUID
from pydantic import BaseModel, Field, ConfigDict

class ChatThreadCreate(BaseModel):
    #这是Pydantic的模型配置，用于自动删除字符串首尾的空格。
    model_config = ConfigDict(
        str_strip_whitespace= True
    )

    title: str = Field(
        default="新会话",
        min_length=1,
        max_length=200
    )

class ChatThreadUpdate(BaseModel):
    model_config = ConfigDict(
        str_strip_whitespace=True
    )

    title:str = Field(
        min_length=1,
        max_length=200
    )

class ChatThreadResponse(BaseModel):

    model_config = ConfigDict(from_attributes=True)

    id: UUID
    title: str
    created_at: datetime
    updated_at: datetime