import os
from langchain_postgres import PGVector
from app.embedder import embeddings

CONNECTION_STRING = os.getenv("DATABASE_URL")
COLLECTION_NAME = "multisource_rag_docs"

def store_chunks(chunks):
    vector_store = PGVector.from_documents( # .documents stands for adding the documents to the vector store
        documents=chunks,
        embedding=embeddings, 
        collection_name=COLLECTION_NAME, # name of the collection in the database
        connection=CONNECTION_STRING, # connect to the db
    )
    return vector_store