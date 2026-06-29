import chromadb

from chromadb.config import Settings


class ChromaManager:

    client = chromadb.PersistentClient(
        path="chroma_db"
    )

    collection = client.get_or_create_collection(
        name="industrial_documents"
    )