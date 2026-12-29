from fastapi import FastAPI
from app.core.config import settings
from app.modules.activities.router import (
    router as activity_router
)
from app.modules.chat_threads.router import (
    router as chat_threads_router
)
from app.modules.users.router import router as user_router

app = FastAPI(
    title="Smart Travel Advisor",
    debug=settings.app_debug,
    version=settings.app_version
)

app.include_router(activity_router)
app.include_router(chat_threads_router)
app.include_router(user_router)

@app.get("/healthy")
async def healthy():

    return {"status": "ok"}