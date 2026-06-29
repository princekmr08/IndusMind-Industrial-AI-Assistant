from app.retrieval.search_engine import (
    SearchEngine
)

from app.retrieval.filter import SearchFormatter

class RetrievalService:

    @staticmethod
    async def retrieve(

        query,

        top_k

    ):

        result = SearchEngine.search(

            query,

            top_k

        )

        return SearchFormatter.format(result)