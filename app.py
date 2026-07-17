import time
import streamlit as st

from src.retrieval.hybrid_retriever import HybridRetriever
from src.generation.rag_chain import ask_question


# -------------------- Page Config --------------------

st.set_page_config(
    page_title="Historical Event Analyst",
    page_icon="📚",
    layout="wide"
)


# -------------------- Cache --------------------

@st.cache_resource
def load_retriever():
    return HybridRetriever()


retriever = load_retriever()


# -------------------- Session State --------------------

if "history" not in st.session_state:
    st.session_state.history = []


# -------------------- Sidebar --------------------

with st.sidebar:

    st.title("📚 Historical Event Analyst")

    st.markdown("---")

    st.subheader("Project")

    st.write("**Embedding Model:**")
    st.success("all-MiniLM-L6-v2")

    st.write("**Vector Database:**")
    st.success("Qdrant")

    st.write("**Retriever:**")
    st.success("Hybrid (Dense + BM25)")

    st.write("**LLM:**")
    st.success("Groq")

    st.write("**Documents:**")
    st.success("190 Chunks")

    st.markdown("---")

    st.subheader("Recent Questions")

    if len(st.session_state.history) == 0:
        st.info("No questions asked yet.")
    else:
        for q in reversed(st.session_state.history[-5:]):
            st.write("•", q)


# -------------------- Main --------------------

st.title("📚 Historical Event Analyst")

st.write(
    """
Ask questions about historical events using a Retrieval-Augmented Generation (RAG) system.

The system retrieves relevant historical documents before generating an answer.
"""
)

st.info("💡 Tip: Click an example question below or type your own.")

st.markdown("---")


# -------------------- Example Questions --------------------

st.subheader("Example Questions")

col1, col2 = st.columns(2)

with col1:

    if st.button("Why did World War I start?"):
        st.session_state.question = "Why did World War I start?"

    if st.button("Who was Gavrilo Princip?"):
        st.session_state.question = "Who was Gavrilo Princip?"

    if st.button("What caused the July Crisis?"):
        st.session_state.question = "What caused the July Crisis?"


with col2:

    if st.button("Why was Franz Ferdinand assassinated?"):
        st.session_state.question = "Why was Franz Ferdinand assassinated?"

    if st.button("What was the Treaty of Versailles?"):
        st.session_state.question = "What was the Treaty of Versailles?"

    if st.button("Explain the assassination of Franz Ferdinand"):
        st.session_state.question = "Explain the assassination of Franz Ferdinand"


st.markdown("---")


# -------------------- Question Box --------------------

question = st.text_input(
    "Ask your question",
    value=st.session_state.get("question", ""),
    placeholder="Example: Why did World War I start?"
)


# -------------------- Ask Button --------------------

if st.button("🔍 Ask Question", use_container_width=True):

    if question.strip() == "":
        st.warning("Please enter a question.")

    else:

        st.session_state.history.append(question)

        start = time.time()

        with st.spinner("Searching historical documents..."):

            result = ask_question(question, retriever)

        end = time.time()

        elapsed = end - start

        st.success(f"Completed in {elapsed:.2f} seconds")

        st.markdown("---")

        st.subheader("Answer")

        st.write(result["answer"])

        st.markdown("---")

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Chunks Retrieved",
            len(result["sources"])
        )

        col2.metric(
            "Retriever",
            "Hybrid"
        )

        col3.metric(
            "Vector DB",
            "Qdrant"
        )

        st.markdown("---")

        st.subheader("Sources Used")

        shown = set()

        for doc in result["sources"]:

            source = doc.metadata.get("source", "Unknown")

            if source not in shown:

                shown.add(source)

                st.write(f"📄 {source}")

        st.markdown("---")

        st.subheader("Retrieved Documents")

        for i, doc in enumerate(result["sources"], start=1):

            with st.expander(f"Document {i}"):

                st.markdown("**Metadata**")

                st.json(doc.metadata)

                st.markdown("**Content**")

                st.write(doc.page_content)

        st.markdown("---")

        st.progress(100)

        st.caption("Retrieval completed successfully.")