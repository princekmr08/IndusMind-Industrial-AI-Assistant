from app.graph.neo4j_manager import Neo4jManager


class GraphRepository:

    @staticmethod
    def create_relation(

        source,

        relation,

        target

    ):

        query = f"""

        MERGE (a:Entity {{name:$source}})

        MERGE (b:Entity {{name:$target}})

        MERGE (a)-[:{relation}]->(b)

        """

        with Neo4jManager.driver.session() as session:

            session.run(

                query,

                source=source,

                target=target

            )