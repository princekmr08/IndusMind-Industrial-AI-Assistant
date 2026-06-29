from app.ocr.image_processor import ImageProcessor
from app.ocr.easyocr_engine import EasyOCREngine


class OCRService:

    engine = EasyOCREngine()

    @classmethod
    async def process(cls, image_path):

        processed = ImageProcessor.preprocess(
            image_path
        )

        text = cls.engine.extract_text(
            processed
        )

        return {

            "text": text,

            "type": "image"

        }