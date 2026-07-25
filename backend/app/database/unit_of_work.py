"""
Unit of Work pattern implementation.
"""
import logging
from typing import Any, Self
from sqlalchemy.ext.asyncio import AsyncSession
from app.database.session import AsyncSessionFactory

logger = logging.getLogger(__name__)

class UnitOfWork:
    """
    Async Unit of Work for managing transactions and repository access.
    """
    def __init__(self, session_factory=AsyncSessionFactory):
        self._session_factory = session_factory
        self.session: AsyncSession | None = None
        
        # Repository placeholders for Phase 2
        # self.users = UserRepository(self.session)

    async def __aenter__(self) -> Self:
        self.session = self._session_factory()
        return self

    async def __aexit__(self, exc_type: Any, exc_val: Any, exc_tb: Any) -> None:
        if self.session is not None:
            if exc_type is not None:
                await self.rollback()
            else:
                await self.commit()
            await self.session.close()
            self.session = None

    async def commit(self) -> None:
        """Commit the current transaction."""
        if self.session:
            try:
                await self.session.commit()
            except Exception as e:
                logger.error(f"Error during commit: {e}")
                await self.session.rollback()
                raise

    async def rollback(self) -> None:
        """Rollback the current transaction."""
        if self.session:
            await self.session.rollback()
