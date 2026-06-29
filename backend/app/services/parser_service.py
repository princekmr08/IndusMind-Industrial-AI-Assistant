from app.parsers.parser_factory import ParserFactory


class ParserService:

    @staticmethod
    async def parse(file_path, extension):

        parser = ParserFactory.get_parser(extension)

        return await parser.parse(file_path)