from app.db.mongodb import mongodb


class BaseRepository:

    collection_name = ""

    @classmethod
    def collection(cls):
        return mongodb.database[cls.collection_name]

    @classmethod
    async def insert(cls, document):
        result = await cls.collection().insert_one(document)
        return str(result.inserted_id)

    @classmethod
   async def find_one(cls, query):
        return await cls.collection().find_one(query)

    @classmethod
   async def update(cls, query, update):
        return await cls.collection().update_one(query, update)

    @classmethod
   async def delete(cls, query):
        return await cls.collection().delete_one(query)