from motor.motor_asyncio import AsyncIOMotorClient
from dotenv import load_dotenv
import os

load_dotenv()

MONGO_URL = os.getenv("MONGODB_URL")
DATABASE_NAME = os.getenv("DATABASE_NAME")


class MongoDB:

    client: AsyncIOMotorClient = None
    database = None


mongodb = MongoDB()


async def connect_to_mongo():

    mongodb.client = AsyncIOMotorClient(MONGO_URL)

    mongodb.database = mongodb.client[DATABASE_NAME]

    print("MongoDB Connected")


async def close_mongo_connection():

    mongodb.client.close()

    print("MongoDB Closed")