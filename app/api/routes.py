from fastapi import APIRouter
from api.endpoints import user as user_router



router = APIRouter()


router.include_router(user_router.router, tags=['USER V1'], prefix='/api/v1')
