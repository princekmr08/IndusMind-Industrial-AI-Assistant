from app.chunking.chunk_manager import ChunkManager

from app.chunking.metadata_builder import MetadataBuilder

from app.repositories.chunk_repository import (
    ChunkRepository
)
import uuid


class ChunkService:

    manager = ChunkManager()

    @classmethod
    async def process(

        cls,

        parsed_document,

        document

    ):

        chunks = cls.manager.split(

            parsed_document["text"]

        )

        

        records = []

        for i, chunk in enumerate(chunks):

            records.append({
                "_id":str(uuid.uuid4()),

                "chunk_no": i + 1,

                "content": chunk,

                "metadata": MetadataBuilder.build(

                    i + 1,

                    document

                )

            })

        await ChunkRepository.insert_many(

            records

        )

        return records