from fastapi import APIRouter

from app.schemas.chat import (
    CreateSession,
    ChatMessage
)

from app.services.memory import MemoryService
from app.services.rag_service import (
    RAGService
)

from app.models.chat_request import (
    ChatRequest
)

router = APIRouter(
    prefix="/chat",
    tags=["Chat"]
)


@router.post("/session")
async def create_chat(data: CreateSession):

    session_id = await MemoryService.create_session(
        data.title
    )

    return {

        "session_id": session_id

    }


@router.post("/message")
async def add_message(data: ChatMessage):

    await MemoryService.add_message(

        data.session_id,

        data.role,

        data.content

    )

    return {

        "message": "Saved"

    }


@router.get("/history/{session_id}")
async def history(session_id: str):

    history = await MemoryService.get_history(session_id)

    return history


@router.post("/ask")

async def ask(

    request: ChatRequest

):

    return await RAGService.ask(

        request.session_id,

        request.question

    )