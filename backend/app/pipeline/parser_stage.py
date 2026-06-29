from app.services.parser_service import ParserService


class ParserStage:

    @staticmethod
    async def process(document):

        parsed = await ParserService.parse(
            document["path"],
            document["extension"]
        )

        return parsed