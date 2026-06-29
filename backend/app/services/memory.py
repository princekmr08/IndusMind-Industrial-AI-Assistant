from bson import ObjectId
from datetime import datetime

from app.db.mongodb import mongodb


class MemoryService:

    @staticmethod
    async def create_session(title: str):

        session = {
            "title": title,
            "created_at": datetime.utcnow()
        }

        result = await mongodb.database.chat_sessions.insert_one(session)

        return str(result.inserted_id)

    @staticmethod
    async def add_message(session_id, role, content):

        message = {

            "session_id": ObjectId(session_id),

            "role": role,

            "content": content,

            "created_at": datetime.utcnow()
        }

        await mongodb.database.messages.insert_one(message)

    @staticmethod
    async def get_history(session_id):

        cursor = mongodb.database.messages.find(

            {
                "session_id": ObjectId(session_id)
            }

        ).sort("created_at", 1)

        history = []

        async for item in cursor:

            history.append({

                "role": item["role"],

                "content": item["content"]

            })

        return history