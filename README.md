# MultiSource_RAG

this project is about building a smart search-and-answer assistant that reads a messy pile of real-world documents (PDFs, tables, notes), answers questions using only what it found, shows its sources, and comes with a report card proving it actually works.
```
MultiSource_RAG / 
├── .gitignore
├── .env
├── .venv/ 
├── requirements.txt
├── docker-compose.yml
├── README.md
├── ui.py               (Streamlit app for the frontend)
└── app/                (ONE folder: all backend logic + the FastAPI app)
    ├── __init__.py
    ├── pdf_reader.py
    ├── chunker.py
    ├── embedder.py
    ├── vector_store.py
    ├── retriever.py
    ├── generator.py
    └── main.py         (the FastAPI app that ties it all together, exposes /chat)
```

## Phase 1: Basic RAG (single PDF source) / Done
- Extract text from a PDF (LangChain PyPDFLoader)
- Split into chunks (RecursiveCharacterTextSplitter, 500 chars, 150 overlap)
- Embed each chunk (Gemini gemini-embedding-001)
- Store chunks + embeddings in Postgres (pgvector, via Docker)
- Retrieve top-k similar chunks for a question (similarity_search)
- Generate an answer using only retrieved context (Gemini Flash)
- Answer includes source file + page number for every claim

## Phase 2: Add messiness (multiple source types)
- Add a URL source: fetch a web page, clean the HTML, extract usable text
- Add a structured database table (e.g., a Postgres table of records)
- Build a router: decides if a question needs document search, a database
  query, or both
- Combine results from both paths into one final answer

## Phase 3: Better retrieval
- Add keyword search (e.g., Postgres full-text search or pg_trgm) alongside
  the existing semantic/embedding search
- Combine both result sets into one list of candidates ("hybrid search") —
  catches matches by meaning AND by exact words/codes/numbers
- Add a re-ranking step: take the combined candidates and sort them more
  carefully by true relevance to the question, so the best chunk ends up on top
- Add source citations to every answer (which document/URL/row it used)

## Phase 4: Evaluation
- Write 30-50 test questions with known correct answers, based on your
  actual source documents
- Build a script that runs each question through the system automatically
- For each answer, score: did it retrieve the right chunk? was the answer
  accurate/faithful to the source? (e.g., using RAGAS or a simple
  LLM-as-judge check)
- Produce a report/score summarizing overall accuracy — this is the proof
  the system works, not just a demo


## Phase 5: Observability
- Log every question asked: the retrieved chunks, the final answer,
  response time, and rough token cost
- Store these logs somewhere queryable (e.g., a Postgres table)
- Optional: a small dashboard showing recent queries, average latency,
  and total cost over time


## Phase 6: Polish & Deployment Safety
- Build a simple web UI (chat box + sources shown alongside answers)
- Containerize the app with Docker
- Before deploying publicly:
  - Limit the demo to 3 curated source documents
  - Rate limit: 10 questions per IP address, resetting every 2 hours
  - Set a hard spending cap on the LLM API account as a final safety net
  - Show remaining questions in the UI so the limit feels intentional
- Deploy (AWS)
- Write a clear README: architecture, decisions made, and evaluation results