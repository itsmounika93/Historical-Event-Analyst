from sklearn.metrics.pairwise import cosine_similarity

from src.embedding.embedder import embedding_model
from src.generation.rag_chain import ask_question


test_questions = [
    {
        "question": "Who was Archduke Franz Ferdinand?",
        "expected": "Archduke Franz Ferdinand was the heir to the Austro-Hungarian throne."
    },
    {
        "question": "What was the Black Hand?",
        "expected": "The Black Hand was a Serbian nationalist secret society."
    },
    {
        "question": "What caused World War I?",
        "expected": "World War I was caused by nationalism, militarism, alliances, imperialism, and the assassination of Archduke Franz Ferdinand."
    },
    {
        "question": "Who assassinated Franz Ferdinand?",
        "expected": "Gavrilo Princip assassinated Archduke Franz Ferdinand."
    },
    {
        "question": "Why did Germany support Austria-Hungary?",
        "expected": "Germany supported Austria-Hungary because of their alliance."
    }
]


def semantic_similarity(answer1, answer2):
    """
    Compute cosine similarity between two answers using embeddings.
    """

    embeddings = embedding_model.embed_documents([answer1, answer2])

    score = cosine_similarity(
        [embeddings[0]],
        [embeddings[1]]
    )[0][0]

    return float(score)


def evaluate():
    scores = []

    print("=" * 80)
    print("Evaluating Historical Event Analyst")
    print("=" * 80)

    for sample in test_questions:

        question = sample["question"]
        expected = sample["expected"]

        generated = ask_question(question)

        score = semantic_similarity(expected, generated)

        scores.append(score)

        print(f"\nQuestion : {question}")
        print(f"Expected : {expected}")
        print(f"Generated: {generated}")
        print(f"Semantic Similarity Score: {score:.2f}")

        print("-" * 80)

    average = sum(scores) / len(scores)

    print("\n" + "=" * 80)
    print(f"Average Semantic Similarity: {average:.2f}")
    print("=" * 80)


if __name__ == "__main__":
    evaluate()