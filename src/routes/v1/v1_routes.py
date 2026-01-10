from routes.v1.users_route import router as users_router
from routes.v1.token_route import router as token_router
from routes.v1.status import router as status_router
from fastapi import APIRouter

router = APIRouter()

router.include_router(users_router, prefix="/users", tags=["users"])
router.include_router(token_router, prefix="/token", tags=["authentication"])
router.include_router(status_router, prefix="/health", tags=["status"])
