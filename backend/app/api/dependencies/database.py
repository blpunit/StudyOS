"""
Database dependencies for FastAPI.
"""
from typing import AsyncGenerator
from sqlalchemy.ext.asyncio import AsyncSession
from app.database.session import AsyncSessionFactory

async def get_db_session() -> AsyncGenerator[AsyncSession, None]:
    """
    Dependency for getting an async database session.
    Yields an AsyncSession and ensures it is closed after the request.
    """
    async with AsyncSessionFactory() as session:
        yield session
