from app.pdf_reader import read_pdf
from app.chunker import text_splitter
from app.vector_store import store_chunks
from app.url_reader import load_url_as_document

def ingest_pdf(path):
    # Step 1: Read the PDF and extract text
    pages = read_pdf(path)

    # Step 2: Split the text into chunks
    chunks = text_splitter.split_documents(pages)

    # Step 3: Store the chunks in the vector store
    vector_store = store_chunks(chunks)

    return vector_store

def ingest_url(url):
    documents = load_url_as_document(url)
    chunks = text_splitter.split_documents(documents)
    vector_store = store_chunks(chunks)
    return vector_store

if __name__ == "__main__":
    ingest_pdf("app/pdfs/sample.pdf")
    