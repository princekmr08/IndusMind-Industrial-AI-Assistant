from docx import Document

from app.parsers.base_parser import BaseParser


class DocxParser(BaseParser):

    async def parse(self, file_path: str):

        doc = Document(file_path)

        text = []

        for para in doc.paragraphs:

            text.append(para.text)

        return {

            "text": "\n".join(text),

            "pages": 1,

            "type": "docx"

        }