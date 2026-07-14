from pathlib import Path

from loguru import logger

# Backend root directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Log directory
LOG_DIR = BASE_DIR / "logs"

LOG_DIR.mkdir(exist_ok=True)

# Remove default logger
logger.remove()

# Console logging
logger.add(
    sink=lambda msg: print(msg, end=""),
    level="INFO",
    colorize=True,
    format="<green>{time:YYYY-MM-DD HH:mm:ss}</green> | "
           "<level>{level}</level> | "
           "<cyan>{name}</cyan>:<cyan>{function}</cyan>:<cyan>{line}</cyan> | "
           "{message}",
)

# File logging
logger.add(
    LOG_DIR / "voiceledger.log",
    rotation="10 MB",
    retention="10 days",
    compression="zip",
    level="INFO",
    enqueue=True,
)

logger.info("Logger initialized successfully.")