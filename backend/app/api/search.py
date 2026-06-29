from fastapi import APIRouter

from app.schemas.search import SearchRequest

from app.services.retrieval_service import (
    RetrievalService
)

router = APIRouter(

    prefix="/search",

    tags=["Semantic Search"]

)


@router.post("/")

async def search(

    request: SearchRequest

):

    return await RetrievalService.retrieve(

        request.query,

        request.top_k

    )