import os

from app.repositories.document_repository import (
    DocumentRepository
)

from app.repositories.chunk_repository import (
    ChunkRepository
)

from app.repositories.vector_repository import (
    VectorRepository
)


class DocumentService:

    @staticmethod
    async def list_documents():

        return await DocumentRepository.get_all()

    @staticmethod
    async def get_document(document_id):

        return await DocumentRepository.get_by_id(
            document_id
        )

    @staticmethod
    async def delete_document(document_id):

        document = await DocumentRepository.get_by_id(
            document_id
        )

        if document is None:

            return {
                "message": "Document not found"
            }

        if os.path.exists(document["path"]):

            os.remove(document["path"])

        await ChunkRepository.delete_by_document(
            document_id
        )

        VectorRepository.delete_by_document(
            document_id
        )

        await DocumentRepository.delete(
            document_id
        )

        return {
            "message": "Document deleted successfully"
        }