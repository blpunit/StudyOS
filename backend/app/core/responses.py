"""
Standard API responses and utilities.
"""
from typing import Any, Generic, Optional, TypeVar
from pydantic import BaseModel

T = TypeVar("T")

class BaseResponse(BaseModel, Generic[T]):
    """Standard success response model."""
    success: bool = True
    message: str = "Operation successful"
    data: Optional[T] = None

class ErrorResponse(BaseModel):
    """Standard error response model."""
    success: bool = False
    message: str
    details: Optional[dict[str, Any]] = None
