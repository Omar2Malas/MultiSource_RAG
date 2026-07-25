from langchain_community.document_loaders import PyPDFLoader

# ---------- 1. Extract text from a PDF ----------
def read_pdf(path): # this will load the pdf file and return a list of pages, each page will have the text of one page of the pdf file
    loader = PyPDFLoader(path)
    pages = loader.load()
    return pages
    