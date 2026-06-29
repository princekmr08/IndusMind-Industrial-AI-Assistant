from pathlib import Path
import uuid


UPLOAD_DIR = Path("uploads")

PDF_DIR = UPLOAD_DIR / "pdf"
IMAGE_DIR = UPLOAD_DIR / "images"
WORD_DIR = UPLOAD_DIR / "word"
EXCEL_DIR = UPLOAD_DIR / "excel"


PDF_DIR.mkdir(parents=True, exist_ok=True)
IMAGE_DIR.mkdir(parents=True, exist_ok=True)
WORD_DIR.mkdir(parents=True, exist_ok=True)
EXCEL_DIR.mkdir(parents=True, exist_ok=True)


class FileManager:

    @staticmethod
    def generate_filename(filename: str):

        ext = filename.split(".")[-1]

        return f"{uuid.uuid4()}.{ext}"


    @staticmethod
    def get_directory(ext: str):

        ext = ext.lower()

        if ext == "pdf":
            return PDF_DIR

        if ext in ["png", "jpg", "jpeg"]:
            return IMAGE_DIR

        if ext == "docx":
            return WORD_DIR

        if ext in ["xlsx", "xls"]:
            return EXCEL_DIR

        raise Exception("Unsupported File")