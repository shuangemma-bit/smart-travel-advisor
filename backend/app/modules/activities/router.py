from fastapi import (
    APIRouter,
    Query,
    Depends,
    HTTPException
)

from .schemas import ActivityResponse
from .service import ActivityService
from .repository import ActivityRepository
from sqlalchemy.ext.asyncio import AsyncSession
from app.infra.database import get_session

router = APIRouter(
    prefix="/api/v1/activities",
    tags=["Activities"]
)


def get_activity_service(session: AsyncSession = Depends(get_session)):

    repository = ActivityRepository(session)

    return ActivityService(repository)


@router.get(
    "",
    response_model=list[ActivityResponse]
)
async def get_activities(
    category: str | None = None,
    max_price: int | None = Query(default=None, ge=0),
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=10, ge=1, le=100),
    service: ActivityService = Depends(
        get_activity_service
    )
):

    return await service.list_activities(
        category,
        max_price,
        skip,
        limit
    )


@router.get("/categories", response_model=list[str])
async def get_categories(
        service: ActivityService = Depends(get_activity_service)
):
    return await service.get_categories()

@router.get(
    "/{activity_id}",
    response_model=ActivityResponse
)
async def get_activity(
    activity_id: int,
    service: ActivityService = Depends(
        get_activity_service
    )
):

    activity = await service.get_activity(
        activity_id
    )

    if activity is None:
        raise HTTPException(
            status_code=404,
            detail="Activity not found"
        )

    return activity

