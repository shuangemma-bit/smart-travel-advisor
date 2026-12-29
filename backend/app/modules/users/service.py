#注册与登陆逻辑
#注册逻辑： 哈希密码 → 创建用户 → 保存数据库。
#登录逻辑： 查询用户 → 验证密码 → 生成 Token。

from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio import AsyncSession
from starlette.concurrency import run_in_threadpool

from app.core.security import (
    hash_password,
    verify_password
)
from app.core.jwt import create_access_token

from .models import User
from .repository import UserRepository
from .schemas import (
    UserRegisterRequest,
    LoginRequest,
    LoginResponse,
    UserResponse
)

class UserConflictError(Exception):
    pass

class UserService:

    def __init__(
            self,
            repository: UserRepository,
            session: AsyncSession
    ):
        self.repository = repository
        self.session = session

    async def register(self, request: UserRegisterRequest):

        hashed = await run_in_threadpool(
            hash_password,request.password
        )

        try:
            async with self.session.begin():

                user = User(
                    username = request.username,
                    email = request.email,
                    password_hash = hashed
                )

                self.repository.add(user)

                await self.session.flush()

        except IntegrityError:
            raise UserConflictError

        return user

    async def login(self,request: LoginRequest):

        user = await self.repository.get_by_username(
            request.username
        )

        if user is None:
            return None

        valid = await run_in_threadpool(
            verify_password,
            request.password,
            user.password_hash
        )

        if not valid:
            return None

        token = create_access_token(user.id)

        return LoginResponse(
            access_token=token,
            user=UserResponse.model_validate(user)
        )

