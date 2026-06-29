from neo4j import GraphDatabase
from app.core.config import settings


class Neo4jManager:

    driver = GraphDatabase.driver(

        settings.neo4j_uri,

        auth=(
            settings.neo4j_username,
            settings.neo4j_password
        )
    )