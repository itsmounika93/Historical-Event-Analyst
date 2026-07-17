from rank_bm25 import BM25Okapi

from src.preprocessing.chunk_loader import load_chunks
from src.retrieval.retriever import get_retriever


class HybridRetriever:

    def __init__(self):
        self.documents = load_chunks()

        self.vector_retriever = get_retriever()

        tokenized_docs = [
            doc.page_content.lower().split()
            for doc in self.documents
        ]

        self.bm25 = BM25Okapi(tokenized_docs)

    def retrieve(self, query, k=5):

        # Dense Retrieval (Qdrant)
        dense_docs = self.vector_retriever.invoke(query)

        # Sparse Retrieval (BM25)
        tokenized_query = query.lower().split()

        scores = self.bm25.get_scores(tokenized_query)

        top_indices = sorted(
            range(len(scores)),
            key=lambda i: scores[i],
            reverse=True
        )[:k]

        sparse_docs = [
            self.documents[i]
            for i in top_indices
        ]

        # Merge Results
        merged = []

        seen = set()

        for doc in dense_docs + sparse_docs:

            text = doc.page_content

            if text not in seen:

                merged.append(doc)

                seen.add(text)

        return merged[:k]



if __name__ == "__main__":

    retriever = HybridRetriever()

    query = "Why was Archduke Franz Ferdinand assassinated?"

    docs = retriever.retrieve(query)

    for i, doc in enumerate(docs, 1):

        print("=" * 60)

        print(f"Result {i}")

        print(doc.page_content[:400])

        print(doc.metadata)

