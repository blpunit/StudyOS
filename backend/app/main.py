"""
FastAPI application entry point.
"""
from fastapi import FastAPI
from app.core.config import settings
from app.core.lifespan import lifespan
from app.core.responses import BaseResponse

app = FastAPI(
    title=settings.PROJECT_NAME,
    openapi_url=f"{settings.API_V1_STR}/openapi.json",
    lifespan=lifespan,
)

@app.get("/health", response_model=BaseResponse[str])
async def health_check():
    """Health check endpoint to verify the application is running."""
    return BaseResponse(success=True, message="StudyOS is running.", data=None)

# Include routers in Phase 2
# app.include_router(api_router, prefix=settings.API_V1_STR)
