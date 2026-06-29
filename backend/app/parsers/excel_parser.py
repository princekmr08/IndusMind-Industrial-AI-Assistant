import pandas as pd

from app.parsers.base_parser import BaseParser


class ExcelParser(BaseParser):

    async def parse(self, file_path: str):

        excel = pd.ExcelFile(file_path)

        text = []

        for sheet in excel.sheet_names:

            df = pd.read_excel(excel, sheet)

            text.append(df.to_string())

        return {

            "text": "\n".join(text),

            "pages": len(excel.sheet_names),

            "type": "excel"

        }
    
#     {
#     "text": "...",
#     "page_count": 42,
#     "metadata": {
#         "title": "...",
#         "author": "...",
#         "created_at": "...",
#         "file_type": "pdf"
#     },
#     "tables": [],
#     "images": [],
#     "parser": "PyMuPDF"
# }