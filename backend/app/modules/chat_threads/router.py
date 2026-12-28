from uuid import UUID

from fastapi import (
    APIRouter,
    Depends,
    Header,
    HTTPException,
    Response
)

from sqlalchemy.ext.asyncio import AsyncSession

from app.infra.database import get_session
from . import repository

from .schemas import (
    ChatThreadCreate,
    ChatThreadUpdate,
    ChatThreadResponse
)

from .repository import ChatThreadRepository
from .service import ChatThreadService

router = APIRouter(
    prefix= "/api/v1/chat-threads",
    tags = ["Chat Threads"]
)

def get_service(
        session: AsyncSession = Depends(get_session)
):
    repository = ChatThreadRepository(session)

    return ChatThreadService(repository,session)

#新增会话
@router.post("",
             response_model=ChatThreadResponse,
             status_code=201)
async def create_thread(
        request: ChatThreadCreate,
        user_id: int = Header(..., alias="x-user-id",gt=0),
        service: ChatThreadService =Depends(get_service)
):
    thread = await service.create(user_id, request.title)

    if thread is None:
        raise HTTPException(
            status_code=404,
            detail="用户不存在"
        )

    return thread

#查询会话
router.get(
    "",
    response_model=list[ChatThreadResponse]
)
async def list_threads(
        user_id: int = Header(..., alias="x-user-id",gt=0),
        service: ChatThreadService = Depends(get_service)
):
    return await service.list_threads(user_id)

#修改标题
router.patch(
    "/{thread_id}",
    response_model=ChatThreadResponse
)
async def rename_thread(
        thread_id: UUID,
        request: ChatThreadUpdate,
        user_id: int = Header(..., alias="x-user-id", gt=0),
        service: ChatThreadService=Depends(get_service)
):
    thread = await service.rename(
        thread_id, user_id, request.title
    )

    if thread is None:
        raise HTTPException(
            status_code=404,
            detail="thread not found"
        )

    return thread

#删除会话
router.delete(
    "/{thread_id}",
    status_code=204
)
async def delete_thread(
        thread_id: UUID,
        user_id: int = Header(...,alias="x-user-id",gt=0),
        service: ChatThreadService= Depends(get_service)
):
    success = await service.delete(
        thread_id, user_id
    )

    if not success:
        raise HTTPException(
            status_code=404,
            detail="Thread not found"
        )