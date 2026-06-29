from fastapi import APIRouter

router = APIRouter()
from app.vector.chroma_manager import ChromaManager

class VectorRepository:

    @staticmethod
    def count():

        return ChromaManager.collection.count()

@router.get("/health")
async def health():

    return {
        "status": "healthy"
    }

@router.get("/count")

def count():

    return {

        "vectors":

        VectorRepository.count()

    }