from app.embeddings.embedding_service import (
    EmbeddingService
)

from app.repositories.vector_repository import (
    VectorRepository
)


class EmbeddingPipeline:

    @classmethod
    def process(cls, chunks):

        for i, chunk in enumerate(chunks):

            embedding = EmbeddingService.embed(

                chunk["content"]

            )

            # print("\n" + "="*70)
            # print(f"Chunk {i+1}")

            # print("Embedding Dimension:", len(embedding))
            # print("First 10 Values:", embedding[:10])
        
        



            VectorRepository.insert(

                chunk_id=str(chunk["_id"]),

                embedding=embedding,

                metadata=chunk["metadata"],

                document=chunk["content"]

            )