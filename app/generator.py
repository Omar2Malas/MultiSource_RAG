import os
from google import genai
from app.retriever import retrieve_chunks

client = genai.Client(api_key=os.getenv("GOOGLE_API_KEY"))

SYSTEM_PROMPT = """You are a helpful assistant that answers questions using ONLY the
provided context. If the answer is not contained in the context, say clearly
that you don't have enough information - do not make anything up.

When you answer, mention which source supports each part of your answer."""


def build_context_block(chunks): # i use this function to prepare the context for the model by formatting the retrieved chunks into a single string.
                                 #This helps the model understand the context better and provide more accurate answers.
    blocks = []
    for i, chunk in enumerate(chunks):
        source = chunk.metadata.get("source", "unknown")
        page = chunk.metadata.get("page", "?")
        blocks.append(f"[Source: {source} | page {page}]\n{chunk.page_content}")
    return "\n\n---\n\n".join(blocks)


def generate_answer(question: str, top_k: int = 5):
    chunks = retrieve_chunks(question, top_k=top_k)
    context = build_context_block(chunks)

    prompt = f"""{SYSTEM_PROMPT}

Context:
{context}

Question: {question}

Answer the question using only the context above."""

    response = client.models.generate_content(
        model="gemini-flash-latest",
        contents=prompt,
    )

    return response.text, chunks