from fastapi import APIRouter

from app.api.routes import analytics, applications, health, workbench

api_router = APIRouter(prefix="/api/v1")
api_router.include_router(health.router)
api_router.include_router(applications.router)
api_router.include_router(workbench.router)
api_router.include_router(analytics.router)
