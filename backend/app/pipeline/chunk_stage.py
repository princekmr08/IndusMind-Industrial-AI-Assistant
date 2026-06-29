from app.services.chunk_service import ChunkService


class ChunkStage:

    @staticmethod
    async def process(parsed_document, document):

        chunks = await ChunkService.process(
            parsed_document,
            document
        )

        return chunks