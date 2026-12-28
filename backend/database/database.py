# required imports

from sqlalchemy import create_engine

from config import settings
from config.logging import logger

DATABASE_URL = settings.database_url

engine = create_engine(
    DATABASE_URL,
    pool_pre_ping=True,
    pool_size=5,
    max_overflow=10,
    echo=False,
)

logger.info("Database engine created successfully.")