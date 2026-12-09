from pymongo import MongoClient
from pymongo.errors import ServerSelectionTimeoutError

from core.config import settings


client = MongoClient(
    settings.MONGO_URL,
    serverSelectionTimeoutMS = 3000
)

mongo_db = client["devvault"]

uploads_collection = mongo_db['uploads']

activity_collection = mongo_db['activities']


def check_mongodb():
    try:
        client.admin.command("ping")
        print("MongoDB connected Successfully")
        return True
    except Exception as e:
        print("MongoDB connection failed:", e)
        return False

def get_mongo_db():
    return mongo_db

def close_mongo_db():
    client.close()
