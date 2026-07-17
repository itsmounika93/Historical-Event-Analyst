from pathlib import Path
from langchain_core.documents import Document

RAW_DATA = Path("data/raw")


def load_documents():
    """
    Load all text files from data/raw and return them as a list.
    """

    documents = []

    for file in RAW_DATA.rglob("*.txt"):

        with open(file, "r", encoding="utf-8") as f:

            text = f.read()

            documents.append(
                Document(
                    page_content=text,
                    metadata={
                        "title": file.stem,
                        "source": str(file)
                    }
                )
            )


    return documents


if __name__ == "__main__":
    docs = load_documents()

    print(f"Total documents: {len(docs)}")

    for doc in docs:
        print(doc.metadata["title"])