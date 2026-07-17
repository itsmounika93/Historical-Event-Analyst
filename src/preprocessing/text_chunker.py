from langchain_text_splitters import RecursiveCharacterTextSplitter
from src.ingestion.document_loader import load_documents
from functools import lru_cache


@lru_cache(maxsize=1)
def load_chunks():
    """
    Load chunks only once.
    """
    return chunk_documents()


def chunk_documents():
    documents = load_documents()

    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200
    )

    chunks = text_splitter.split_documents(documents)

    print(f"Total chunks: {len(chunks)}")

    return chunks


if __name__ == "__main__":
    chunk_documents()