#获取当前登录用户

from typing import Annotated

import jwt
from fastapi import Depends, HTTPException
from fastapi.security import (
    HTTPBearer,
    HTTPAuthorizationCredentials
)

from app.core.jwt import decode_access_token  # 验证Token
from app.infra.database import AsyncSessionFactory  # 创建数据库会话
from app.modules.users import repository
from app.modules.users.repository import UserRepository
from app.modules.users.schemas import UserResponse

bearer_scheme = HTTPBearer(auto_error=False)

async def get_current_user(
    credentials: HTTPAuthorizationCredentials | None
    = Depends(bearer_scheme)
):
    error = HTTPException(
        status_code=401,
        detail="Invalid or expired token",
        headers={"WWW-Authenticate": "Bearer"}
    )

    if credentials is None:
        raise error

    try:
        user_id = decode_access_token(
            credentials.credentials
        )

        if user_id <=0:
            raise ValueError()
    except(jwt.InvalidTokenError, ValueError, TypeError):
        raise error

    async with AsyncSessionFactory() as session:

        repository = UserRepository(session)

        user = await repository.get_by_id(user_id)

        if user is None:
            raise error

        return UserResponse.model_validate(user)

CurrentUser = Annotated[
    UserResponse,
    Depends(get_current_user)
]