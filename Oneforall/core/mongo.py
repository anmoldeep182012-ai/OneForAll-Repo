from motor.motor_asyncio import AsyncIOMotorClient
from pymongo import MongoClient

import config

from ..logging import LOGGER


if not config.MONGO_DB_URI:
    raise RuntimeError("MONGO_DB_URI is required. Configure it in the deployment environment.")

# Use only the deployment-provided MongoDB URI; never fall back to an
# embedded credential or create a temporary bot account/database.
_async_client = AsyncIOMotorClient(config.MONGO_DB_URI)
_sync_client = MongoClient(config.MONGO_DB_URI)

mongodb = _async_client.Oneforall
db = mongodb
rules_collection = db["rules"]
pymongodb = _sync_client.Oneforall

LOGGER(__name__).info("MongoDB clients initialized from configured URI.")
