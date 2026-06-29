from app.parsers.base_parser import BaseParser
from app.services.ocr_service import OCRService


class ImageParser(BaseParser):

    async def parse(self, file_path: str):

         return await OCRService.process(
            file_path
        )