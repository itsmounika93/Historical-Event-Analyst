from src.generation.prompt import prompt
from src.generation.llm import llm
from src.retrieval.reranker import Reranker

reranker = Reranker()

def ask_question(question: str, retriever):
    """
    Ask a question using the provided retriever.
    """

    # Retrieve documents
    docs = retriever.retrieve(question, k=10)

    docs = reranker.rerank(
        question,
        docs,
        top_k=5
    )
    # Create context
    context = "\n\n".join(
        [
            f"Source: {doc.metadata.get('title', 'Unknown')}\n\n{doc.page_content}"
            for doc in docs
        ]
    )

    # Format prompt
    formatted_prompt = prompt.format(
        context=context,
        question=question
    )

    # Generate answer
    response = llm.invoke(formatted_prompt)

    return {
        "answer": response.content,
        "sources": docs
    }