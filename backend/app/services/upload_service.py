import os

from datetime import datetime

from app.repositories.document_repository import DocumentRepository

from app.utils.file_manager import FileManager
from app.services.parser_service import ParserService
from app.services.chunk_service import ChunkService
from app.services.embedding_pipeline import EmbeddingPipeline


class UploadService:

    @staticmethod
    async def upload(file):

        extension = file.filename.split(".")[-1]

        directory = FileManager.get_directory(extension)

        filename = FileManager.generate_filename(file.filename)

        filepath = os.path.join(directory, filename)

        content = await file.read()

        with open(filepath, "wb") as f:

            f.write(content)

        document = {

            "filename": file.filename,

            "stored_filename": filename,

            "path": filepath,

            "extension": extension,

            "status": "UPLOADED",

            "uploaded_at": datetime.utcnow()
        }

        document_id = await DocumentRepository.create(document)
        document["_id"] = document_id
        parsed_document = await ParserService.parse( filepath,extension)

       

        # print("\n========== OCR OUTPUT ==========")
        # print(parsed_document)  
        # print("================================")

        chunks = await ChunkService.process(
               parsed_document, document)
        
        EmbeddingPipeline.process(chunks)
      
        return {

            "id": document_id,

            "filename": file.filename,

            "status": "UPLOADED",

            "uploaded_at": document["uploaded_at"]
        }