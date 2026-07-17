from pathlib import Path

#from qdrant_client import QdrantClient
from langchain_qdrant import QdrantVectorStore


from src.embedding.embedder import embedding_model
from src.preprocessing.text_chunker import chunk_documents

QDRANT_PATH = "data/qdrant"

COLLECTION_NAME = "historical_events"

def create_vector_store():
    """
    Create Qdrant vector database
    """
    documents = chunk_documents()

    #client = QdrantClient(path=QDRANT_PATH)

    vector_store = QdrantVectorStore.from_documents(
        documents=documents,
        embedding=embedding_model,
        path=QDRANT_PATH,
        collection_name=COLLECTION_NAME,
    )
    print("Qdrant vector database created successfully.")

    return vector_store

if __name__ == "__main__":
    create_vector_store()


