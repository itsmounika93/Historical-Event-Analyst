from langchain_qdrant import QdrantVectorStore

from src.embedding.embedder import embedding_model

QDRANT_PATH = "data/qdrant"
COLLECTION_NAME = "historical_events"

def get_vector_store():
    """
    Load the existing Qdrant vector store
    """
    
    vector_store = QdrantVectorStore.from_existing_collection(
        embedding = embedding_model,
        path = QDRANT_PATH,
        collection_name = COLLECTION_NAME
    )

    return vector_store


def get_retriever(k: int = 5):
    """
    Create and return a retriever from the Qdrant vector store.
    """

    vector_store = get_vector_store()

    retriever = vector_store.as_retriever(
        search_kwargs={"k": k}
       
        
    )

    return retriever

    #retriever = vector_store.as_retriever(
    #    search_kwargs={"k": 3}
    #)
    
if __name__ == "__main__":



    query = "When did World War I start?"

    print("\nUsing Retriever")
    print("=" * 60)

    retriever = get_retriever()
    results = retriever.invoke(query)

    for i, doc in enumerate(results, start=1):
        print(f"\nResult {i}")
        print("=" * 60)
        print("Metadata:", doc.metadata)
        print(doc.page_content[:300])

    print("\n\nUsing Similarity Search with Scores")
    print("=" * 60)

    vector_store = get_vector_store()

    scored_results = vector_store.similarity_search_with_score(
        query, 
        k=5
    )

    for i, (doc, score) in enumerate(scored_results, start=1):
        print(f"\nResult {i}")
        print("-" * 60)
        print(f"Score: {score:.4f}")
        print("Metadata:", doc.metadata)
        print(doc.page_content[:300])