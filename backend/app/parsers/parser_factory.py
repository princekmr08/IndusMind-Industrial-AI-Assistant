from app.parsers.pdf_parser import PDFParser
from app.parsers.docx_parser import DocxParser
from app.parsers.excel_parser import ExcelParser
from app.parsers.image_parser import ImageParser


class ParserFactory:

    @staticmethod
    def get_parser(extension: str):

        extension = extension.lower()

        if extension == "pdf":
            return PDFParser()

        if extension == "docx":
            return DocxParser()

        if extension in ["xlsx", "xls"]:
            return ExcelParser()

        if extension in ["png", "jpg", "jpeg"]:
            return ImageParser()

        raise Exception("Unsupported file type")