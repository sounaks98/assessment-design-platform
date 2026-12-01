"""Relational storage port and SQLAlchemy session factory placeholder."""

from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker

from assessment_platform.core.config import get_settings


class Base(DeclarativeBase):
    pass


_engine = None


def get_engine():
    global _engine
    if _engine is None:
        _engine = create_engine(get_settings().database_url, pool_pre_ping=True)
    return _engine


def get_session_local():
    return sessionmaker(autocommit=False, autoflush=False, bind=get_engine())