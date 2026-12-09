from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase
from potfolio.core.config import get_settings

# database engine creating.
engine = create_engine(get_settings().database_url, echo=False)

# database session maker.
sessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
    autocommit=False
)

# Base class for all models.
class Base(DeclarativeBase):
    pass

# Database Dependency
def get_db():
    db = sessionLocal()

    try:
        yield db
    finally:
        db.close()

