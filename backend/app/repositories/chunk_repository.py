from app.db.mongodb import mongodb


class ChunkRepository:

    @staticmethod
    async def insert_many(chunks):

        await mongodb.database.chunks.insert_many(chunks)

    

    @staticmethod
    async def delete_by_document(document_id):

        await mongodb.database.chunks.delete_many(

            {
                "metadata.document_id": document_id
            }

        )