#专门负责初始化大模型。

from langchain.chat_models import init_chat_model
from openai import api_key, timeout, max_retries

from app.core.config import settings

model = init_chat_model(
    settings.llm_model,
    model_provider="deepseek",
    api_key=settings.deepseek_api_key,
    timeout = 30,
    max_retries=2
)