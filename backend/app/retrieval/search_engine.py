from app.embeddings.embedding_service import (
    EmbeddingService
)

from app.vector.chroma_manager import (
    ChromaManager
)


class SearchEngine:

    @staticmethod
    def search(

        query: str,

        top_k: int = 5

    ):

        embedding = EmbeddingService.embed(query)

        # ===== DEBUG =====
        # results = ChromaManager.collection.get()

        # print("\n========== CHROMA DEBUG ==========")
        # print("Total vectors:", len(results["ids"]))

        # doc_ids = set()

        # for meta in results["metadatas"]:
        #     doc_ids.add(meta["document_id"])

        # print("Unique document ids:")
        # for d in doc_ids:
        #     print(d)

        # print("==================================\n")
        # =================

        results = ChromaManager.collection.query(

            query_embeddings=[embedding],

            n_results=top_k

        )
        # print("\n" + "="*80)
        # print("RETRIEVAL RESULTS")
        # print("="*80)

        # for i in range(len(results["ids"][0])):
        #     print(f"\nResult {i+1}")
        #     print("Distance:", results["distances"][0][i])
        #     print("Metadata:", results["metadatas"][0][i])
        #     print("Content:")
        #     print(results["documents"][0][i])
        #     print("-"*80)

        return results