import os

import streamlit as st
from dotenv import load_dotenv
from pinecone import Pinecone

st.set_page_config(
    page_title="Smart Lecture Notes Search",
    page_icon="📚"
)

load_dotenv()

api_key = os.getenv("PINECONE_API_KEY")

if not api_key:
    st.error("PINECONE_API_KEY was not found.")
    st.stop()

pc = Pinecone(api_key=api_key)

INDEX_NAME = "study-notes-search"
NAMESPACE = "university-notes"

index = pc.Index(INDEX_NAME)

st.title("📚 Smart Lecture Notes Search")

st.write(
    "Ask a question about Data Analytics, Software Quality "
    "or Computer Architecture."
)

question = st.text_input(
    "Enter your question",
    placeholder="Example: What happens when the next instruction is unknown?"
)

if st.button("Search Notes"):
    if not question.strip():
        st.warning("Please enter a question.")
    else:
        try:
            results = index.search(
                namespace=NAMESPACE,
                query={
                    "top_k": 5,
                    "inputs": {
                        "text": question
                    }
                }
            )

            hits = results["result"]["hits"]

            if not hits:
                st.info("No matching notes were found.")
            else:
                st.subheader("Most relevant notes")

                for number, hit in enumerate(hits, start=1):
                    fields = hit.fields

                    with st.container(border=True):
                        st.markdown(
                            f"### {number}. {fields.get('topic', 'Note')}"
                        )

                        st.write(fields.get("chunk_text", ""))

                        st.caption(
                            f"Module: {fields.get('module', 'Unknown')} | "
                            f"Similarity score: {hit.score:.4f}"
                        )

        except Exception as error:
            st.error(f"Search failed: {error}")
