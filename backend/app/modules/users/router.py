from fastapi import (
    APIRouter,
    Depends,
    HTTPException
)
from sqlalchemy.ext.asyncio import AsyncSession

from app.infra.database import get_session
from app.middleware.auth import CurrentUser

from .repository import UserRepository
from .service import UserService, UserConflictError
from .schemas import (
    UserRegisterRequest,
    UserResponse,
    LoginRequest,
    LoginResponse
)

router = APIRouter(
    prefix="/api/v1/auth",
    tags=["Auth"]
)

def get_service(
        session: AsyncSession = Depends(get_session)
):
    repository= UserRepository(session)

    return UserService(repository,session)

@router.post(
    "/register",
    response_model=UserResponse,
    status_code=201
)
async def register(
        request: UserRegisterRequest,
        service: UserService = Depends(get_service)
):
    try:
        return await service.register(request)

    except UserConflictError:
        raise HTTPException(
            status_code=409,
            detail="Username or email already exists"
        )

@router.post(
    "/login",
    response_model=LoginResponse
)
async def login(
    request: LoginRequest,
    service: UserService = Depends(get_service)
):

    result = await service.login(request)

    if result is None:
        raise HTTPException(
            status_code=401,
            detail="Invalid username or password"
        )

    return result


@router.get(
    "/me",
    response_model=UserResponse
)
async def get_me(user: CurrentUser):

    return user
