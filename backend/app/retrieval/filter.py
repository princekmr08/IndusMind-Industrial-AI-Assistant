class SearchFormatter:

    @staticmethod
    def format(results):

        response = []

        docs = results["documents"][0]
        meta = results["metadatas"][0]
        ids = results["ids"][0]
        dist = results["distances"][0]

        for i in range(len(ids)):

            response.append({

                "chunk_id": ids[i],

                "content": docs[i],

                "metadata": meta[i],

                "distance": dist[i]

            })
        response.sort(key=lambda x: x["distance"])

        return response