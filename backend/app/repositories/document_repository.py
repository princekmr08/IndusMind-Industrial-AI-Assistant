from datetime import datetime
from bson import ObjectId
from app.db.mongodb import mongodb


class DocumentRepository:

    @staticmethod
    async def create(document):

        result = await mongodb.database.documents.insert_one(document)

        return str(result.inserted_id)
    
    @staticmethod
    async def get_all():

        documents = []

        cursor = mongodb.database.documents.find()

        async for doc in cursor:

            doc["_id"] = str(doc["_id"])

            documents.append(doc)

        return documents

    @staticmethod
    async def get_by_id(document_id):

        doc = await mongodb.database.documents.find_one(
            {
                "_id": ObjectId(document_id)
            }
        )

        if doc:

            doc["_id"] = str(doc["_id"])

        return doc
    
    @staticmethod
    async def delete(document_id):

        await mongodb.database.documents.delete_one(

            {
                "_id": ObjectId(document_id)
            }

        )