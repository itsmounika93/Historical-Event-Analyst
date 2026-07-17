# 📚 Historical Event Analyst using RAG

A Retrieval-Augmented Generation (RAG) application that answers historical questions using custom historical documents instead of relying only on the Large Language Model's internal knowledge.

The application retrieves the most relevant document chunks using Hybrid Retrieval (Dense + Sparse Search) and generates context-aware answers using a Groq-hosted Large Language Model.

---

# Features

- Retrieval-Augmented Generation (RAG)
- Qdrant Vector Database
- Hybrid Retrieval
  - Dense Retrieval (Embeddings)
  - Sparse Retrieval (BM25)
- HuggingFace Sentence Transformers
- Groq LLM Integration
- LangChain Framework
- Streamlit Web Interface
- Source Document Display
- Context-based Question Answering

---

# Tech Stack

| Technology | Purpose |
|------------|---------|
| Python | Programming Language |
| LangChain | RAG Pipeline |
| Qdrant | Vector Database |
| HuggingFace | Embeddings |
| sentence-transformers | Embedding Model |
| BM25 | Keyword Retrieval |
| Groq | Large Language Model |
| Streamlit | User Interface |

---

# Project Structure

```
historical_event_analyst
│
├── app.py
├── requirements.txt
├── README.md
│
├── data
│   ├── raw
│   └── qdrant
│
└── src
    ├── embedding
    │      embedder.py
    │
    ├── ingestion
    │      document_loader.py
    │
    ├── preprocessing
    │      text_chunker.py
    │
    ├── retrieval
    │      vector_store.py
    │      retriever.py
    │      hybrid_retriever.py
    │
    ├── generation
    │      llm.py
    │      prompt.py
    │      rag_chain.py
    │
    ├── evaluation
    │      evaluator.py
    │
    └── utils
```

---

# Workflow

```
Historical Documents
        │
        ▼
Document Loader
        │
        ▼
Text Chunking
        │
        ▼
Embeddings
        │
        ▼
Qdrant Vector Database
        │
        ▼
Hybrid Retrieval
(Dense + BM25)
        │
        ▼
Relevant Context
        │
        ▼
Prompt Template
        │
        ▼
Groq LLM
        │
        ▼
Final Answer
```

---

# Installation

## Clone the Repository

```bash
git clone https://github.com/yourusername/historical_event_analyst.git

cd historical_event_analyst
```

---

## Create Virtual Environment

Windows

```bash
python -m venv .venv
```

Activate

```bash
.venv\Scripts\activate
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

# Environment Variables

Create a `.env` file.

```
GROQ_API_KEY=your_groq_api_key
HF_TOKEN=your_huggingface_token
```

HF_TOKEN is optional but recommended for faster HuggingFace downloads.

---

# Create Vector Database

```bash
python -m src.retrieval.vector_store
```

---

# Run Streamlit

```bash
streamlit run app.py
```

---

# Example Questions

- Why did World War I start?
- Who was Gavrilo Princip?
- What caused the assassination of Archduke Franz Ferdinand?
- Explain the July Crisis.
- What was the Treaty of Versailles?
- Why did Germany invade Belgium?
- What were the main causes of World War I?
- Who formed the Triple Alliance?
- Explain the Schlieffen Plan.
- What happened after the assassination in Sarajevo?

---

# Retrieval Pipeline

## Dense Retrieval

Semantic search using

```
sentence-transformers/all-MiniLM-L6-v2
```

Stored inside

```
Qdrant
```

---

## Sparse Retrieval

Keyword-based search using

```
BM25
```

---

## Hybrid Retrieval

The application combines

- Dense Retrieval
- BM25 Retrieval

Duplicate documents are removed before sending context to the LLM.

---

# Prompt Engineering

The LLM is instructed to

- Answer only from retrieved context
- Avoid hallucinations
- Mention when information is unavailable
- Produce concise answers

---

# Evaluation

The project includes an evaluation module to test question-answering performance using sample historical queries.

Run:

```bash
python -m src.evaluation.evaluator
```

---

# Sample Output

**Question**

```
Why was Archduke Franz Ferdinand assassinated?
```

**Answer**

```
A group of conspirators planned to assassinate Archduke Franz Ferdinand.
After a wrong turn placed his vehicle directly in front of Gavrilo Princip,
Princip seized the opportunity and fatally shot both Franz Ferdinand and his wife Sophie.
```

---

# Future Improvements

- Cross-Encoder Reranking
- Conversation Memory
- Chat History
- Response Streaming
- Docker Deployment
- Cloud Deployment
- Unit Testing
- Logging
- Authentication

---

# Skills Demonstrated

- Retrieval-Augmented Generation (RAG)
- Vector Databases
- Hybrid Search
- Prompt Engineering
- LangChain
- Embedding Models
- Large Language Models
- Streamlit
- Python
- Information Retrieval
- Semantic Search

---

# Author

**N. Mounika**

Aspiring AI Developer | Python | Generative AI | LangChain | RAG | Machine Learning

LinkedIn:
linkedin.com/in/nagaladoddi-mounika-591ba9277



GitHub:
https://github.com/itsmounika93