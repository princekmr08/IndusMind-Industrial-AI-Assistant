from app.vector.chroma_manager import (
    ChromaManager
)


class VectorRepository:

    @staticmethod
    def insert(

        chunk_id,

        embedding,

        metadata,

        document

    ):

        ChromaManager.collection.add(

            ids=[chunk_id],

            embeddings=[embedding],

            documents=[document],

            metadatas=[metadata]

        )

        # print("=" * 60)
        # print("VECTOR INSERTED")
        # print("Chunk ID:", chunk_id)
        # print("Total Vectors:", ChromaManager.collection.count())
        # print("=" * 60)

    @staticmethod
    def delete_by_document(document_id):

        results = ChromaManager.collection.get()

        ids = []
        metadatas = results["metadatas"]

        for i, meta in enumerate(metadatas):

            if meta["document_id"] == document_id:

                ids.append(results["ids"][i])

        if ids:

            ChromaManager.collection.delete(ids=ids)