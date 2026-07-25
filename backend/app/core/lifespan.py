"""
Application lifespan management (startup/shutdown).
"""
import logging
from contextlib import asynccontextmanager
from fastapi import FastAPI
from app.core.logging import setup_logging
from app.database.session import engine

logger = logging.getLogger(__name__)

@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Lifespan context manager for FastAPI.
    Handles startup and shutdown events.
    """
    # Startup
    setup_logging()
    logger.info("Starting up StudyOS...")
    
    # Initialize database connection or other resources if necessary
    logger.info("Database engine configured.")
    
    yield
    
    # Shutdown
    logger.info("Shutting down StudyOS...")
    await engine.dispose()
    logger.info("Database engine disposed.")
