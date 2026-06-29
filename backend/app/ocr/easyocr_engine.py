import easyocr

from app.ocr.base_ocr import BaseOCR


class EasyOCREngine(BaseOCR):

    def __init__(self):

        self.reader = easyocr.Reader(
            ['en'],
            gpu=False
        )

    def extract_text(self, image):

        result = self.reader.readtext(
            image,
            detail=0
        )

        return "\n".join(result)