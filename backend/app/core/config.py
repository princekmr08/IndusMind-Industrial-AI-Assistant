from pydantic_settings import BaseSettings


class Settings(BaseSettings):

    mongodb_url: str

    database_name: str

    groq_api_key: str

    chroma_path: str

    neo4j_uri: str
    neo4j_username: str
    neo4j_password: str

    class Config:
        env_file = ".env"


settings = Settings()