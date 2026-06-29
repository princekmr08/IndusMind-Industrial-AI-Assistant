from app.services.embedding_pipeline import (
    EmbeddingPipeline
)


class EmbeddingStage:

    @staticmethod
    async def process(chunks):

        EmbeddingPipeline.process(chunks)