from app.embeddings.embedding_model import (
    EmbeddingModel
)


class EmbeddingService:

    model = EmbeddingModel.load()

    @classmethod
    def embed(cls, text):

        return cls.model.encode(
            text,
            normalize_embeddings=True
        ).tolist()