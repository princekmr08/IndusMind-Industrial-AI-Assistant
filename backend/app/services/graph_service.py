from app.graph.entity_extractor import EntityExtractor
from app.graph.graph_repository import GraphRepository


class GraphService:

    @staticmethod
    async def process(text):

        entities = EntityExtractor.extract(text)

        pump = None

        manufacturer = None

        component = None

        failure = None

        for item in entities:

            if "pump" in item:
                pump = item["pump"]

            if "manufacturer" in item:
                manufacturer = item["manufacturer"]

            if "component" in item:
                component = item["component"]

            if "failure" in item:
                failure = item["failure"]

        if pump and manufacturer:

            GraphRepository.create_relation(

                pump,

                "MANUFACTURED_BY",

                manufacturer

            )

        if pump and component:

            GraphRepository.create_relation(

                pump,

                "HAS_COMPONENT",

                component

            )

        if component and failure:

            GraphRepository.create_relation(

                component,

                "HAS_FAILURE",

                failure

            )