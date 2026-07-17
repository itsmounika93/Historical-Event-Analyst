from langchain_core.prompts import ChatPromptTemplate

prompt = ChatPromptTemplate.from_template(
    """
You are a helpful Historical Event Analyst.

Use only the information provided in the context to answer the user's question.

If the answer is not present in the context, respond with:
"I don't have enough information in the provided context to answer this question."

Do not make up facts.
Do not use your own knowledge.
Keep your answer clear and concise.

Context:
{context}

Question:
{question}

Answer:
"""
)