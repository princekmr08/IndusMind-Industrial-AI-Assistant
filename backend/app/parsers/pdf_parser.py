import fitz

from app.parsers.base_parser import BaseParser


class PDFParser(BaseParser):

    async def parse(self, file_path: str):

        doc = fitz.open(file_path)

        pages = []

        for page in doc:

            pages.append(page.get_text())

        doc.close()

        return {

            "text": "\n".join(pages),

            "pages": len(pages),

            "type": "pdf"

        }