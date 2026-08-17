from __future__ import annotations
import logging
from pymongo import AsyncMongoClient
from pymongo.asynchronous.database import AsyncDatabase

from app.core.config import get_settings


logger = logging.getLogger(__name__)


_client: AsyncMongoClient | None = None
_db: AsyncDatabase | None = None


async def connect() -> None:
  
    global _client, _db

    if _client is not None:
        return

    settings = get_settings()

    client = AsyncMongoClient(
        settings.MONGODB_URL,
        maxPoolSize=50,
        minPoolSize=1,
        serverSelectionTimeoutMS=5_000,
        tz_aware=True,
    )

    try:
        await client.admin.command("ping")

        db = client[settings.MONGODB_DB]

    except Exception:
        await client.close()
        raise

    _client = client
    _db = db

    logger.info(
        "Connected to MongoDB: %s",
        settings.MONGODB_DB,
    )


async def disconnect() -> None:


    global _client, _db

    if _client is not None:
        await _client.close()

    _client = None
    _db = None

    logger.info("MongoDB disconnected")


def get_client() -> AsyncMongoClient:
    
    if _client is None:
        raise RuntimeError(
            "Database not connected. "
            "Call connect() during application startup."
        )

    return _client


def get_db() -> AsyncDatabase:
    
    if _db is None:
        raise RuntimeError(
            "Database not connected. "
            "Call connect() during application startup."
        )

    return _db


async def ping() -> dict[str, bool]:
    
    result = await get_client().admin.command("ping")

    return {
        "ok": bool(result.get("ok")),
    }