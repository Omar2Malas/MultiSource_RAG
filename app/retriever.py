import os
from langchain_postgres import PGVector
from app.embedder import embeddings

CONNECTION_STRING = os.getenv("DATABASE_URL")
COLLECTION_NAME = "multisource_rag_docs"

# Reconnect to the SAME collection that ingest.py already stored chunks in
# This does not create new data - it just gives us a handle to search it
vector_store = PGVector(
    embeddings=embeddings,
    collection_name=COLLECTION_NAME,
    connection=CONNECTION_STRING,
)


def retrieve_chunks(question: str, top_k: int = 5):
    results = vector_store.similarity_search(question, k=top_k)
    return results