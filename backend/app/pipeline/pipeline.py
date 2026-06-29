from app.pipeline.parser_stage import ParserStage
from app.pipeline.chunk_stage import ChunkStage
from app.pipeline.embedding_stage import EmbeddingStage
from app.services.graph_service import GraphService

class DocumentPipeline:

    @staticmethod
    async def process(document):

        parsed_document = await ParserStage.process(
            document
        )

        await GraphService.process(

    parsed_document.text

)

        chunks = await ChunkStage.process(
            parsed_document,
            document
        )

        EmbeddingStage.process(
            chunks
        )