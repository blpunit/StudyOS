"""
Unit of Work dependencies for FastAPI.
"""
from app.database.unit_of_work import UnitOfWork

def get_uow() -> UnitOfWork:
    """
    Dependency for getting the Unit of Work.
    Instantiates a new UnitOfWork for the current request.
    """
    return UnitOfWork()
