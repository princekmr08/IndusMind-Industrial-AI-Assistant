from abc import ABC
from abc import abstractmethod


class BaseParser(ABC):

    @abstractmethod
    async def parse(self, file_path: str):
        pass