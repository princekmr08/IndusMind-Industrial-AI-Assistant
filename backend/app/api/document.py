from fastapi import APIRouter
from fastapi import UploadFile
from fastapi import File

from app.services.upload_service import UploadService
from app.services.document_service import (
    DocumentService
)

router = APIRouter(

    prefix="/documents",

    tags=["Documents"]

)


@router.post("/upload")

async def upload_document(

    file: UploadFile = File(...)

):

    return await UploadService.upload(file)



@router.get("/")
async def get_documents():

    return await DocumentService.list_documents()



@router.get("/{document_id}")
async def get_document(document_id: str):

    return await DocumentService.get_document(
        document_id
    )


@router.delete("/{document_id}")
async def delete_document(document_id: str):

    return await DocumentService.delete_document(
        document_id
    )