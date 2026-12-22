
import streamlit as st
import numpy as np
import faiss
from pypdf import PdfReader
from sentence_transformers import SentenceTransformer

st.set_page_config(
    page_title="VectorMind",
    page_icon="🧠",
    layout="wide"
)

st.title("VectorMind")
st.subheader("AI-Powered Semantic Document Search")

st.write("Upload a PDF and search its content using natural language.")

@st.cache_resource
def load_model():
    return SentenceTransformer("all-MiniLM-L6-v2")

uploaded_file = st.file_uploader(
    "Upload your PDF document",
    type=["pdf"]
)

if uploaded_file is not None:

    reader = PdfReader(uploaded_file)
    chunks = []

    for i, page in enumerate(reader.pages):

        words = (page.extract_text() or "").split()

        for start in range(0, len(words), 120):

            chunks.append({
                "page": i + 1,
                "text": " ".join(words[start:start + 150])
            })

    if not chunks:
        st.warning("No readable text found in this PDF.")
        st.stop()

    st.success("Document uploaded successfully!")

    st.write("Total pages:", len(reader.pages))
    st.write("Text chunks:", len(chunks))

    query = st.text_input("Ask a question about your document")

    if st.button("Search"):

        if not query.strip():
            st.warning("Please enter a question.")
            st.stop()

        with st.spinner("Searching document..."):

            model = load_model()

            texts = [chunk["text"] for chunk in chunks]

            embeddings = model.encode(
                texts,
                normalize_embeddings=True
            )

            embeddings = np.asarray(
                embeddings, dtype=np.float32
            )

            index = faiss.IndexFlatIP(embeddings.shape[1])
            index.add(embeddings)

            query_vector = model.encode(
                [query],
                normalize_embeddings=True
            )

            query_vector = np.asarray(
                query_vector, dtype=np.float32
            )

            scores, indices = index.search(
                query_vector, min(3, index.ntotal)
            )

        st.subheader("Search Results")

        for rank, (score, idx) in enumerate(
            zip(scores[0], indices[0]), 1
        ):

            with st.container(border=True):

                st.markdown(f"### Result {rank}")

                st.write("Page:", chunks[idx]["page"])

                st.write(
                    "Similarity Score:",
                    round(float(score), 4)
                )

                st.write(chunks[idx]["text"])
