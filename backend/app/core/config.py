from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import Field
from typing import Optional

class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env", env_ignore_empty=True, extra="ignore"
    )
    
    # Database
    DATABASE_URL: str = Field(
        default="postgresql+asyncpg://postgres:postgres@localhost:5432/studyos",
        description="Database URL for SQLAlchemy 2.0 Async"
    )
    
    # Directories
    UPLOAD_DIR: str = Field(default="uploads", description="Directory for uploaded documents")
    STORAGE_DIR: str = Field(default="storage", description="Directory for processed storage")
    
    # AI Configuration Placeholders
    AI_MODEL_NAME: str = Field(default="gpt-4", description="Placeholder for AI model name")
    AI_API_KEY: Optional[str] = Field(default=None, description="Placeholder for AI API Key")
    
    # Logging
    LOG_LEVEL: str = Field(default="INFO", description="Application log level")
    
    # App
    PROJECT_NAME: str = "StudyOS"
    API_V1_STR: str = "/api/v1"
    
settings = Settings()
