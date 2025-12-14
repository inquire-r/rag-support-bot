from fastapi import FastAPI
from pydantic import BaseModel

from crawling.crawler import crawl_website
from extraction.text_extractor import extract_clean_text
from chunking.chunker import chunk_text
from embeddings.embedder import Embedder
from vector_storage.vector_store import VectorStore
from retrieval.retriever import Retriever, AnswerGenerator

app = FastAPI(title="RAG Support Bot")

embedder = Embedder()
vector_store = None
retriever = None
answer_generator = AnswerGenerator()

class CrawlRequest(BaseModel):
    baseUrl: str

class AskRequest(BaseModel):
    question: str

@app.post("/crawl")
def crawl_site(req: CrawlRequest):
    global vector_store, retriever
    pages = crawl_website(req.baseUrl)
    cleaned = extract_clean_text(pages)
    chunks = chunk_text(cleaned)
    embedded = embedder.embed_chunks(chunks)

    vector_store = VectorStore(len(embedded[0]["embedding"]))
    vectors = [c["embedding"] for c in embedded]
    metadata = [{k: c[k] for k in ["chunk_id", "parent_url", "page_title", "chunk_text"]} for c in embedded]
    vector_store.add(vectors, metadata)
    retriever = Retriever(embedder, vector_store)

    return {"status": "success", "pages": len(pages), "chunks": len(chunks)}

@app.post("/ask")
def ask(req: AskRequest):
    if retriever is None:
        return {"error": "Run /crawl first"}
    chunks = retriever.retrieve(req.question)
    return answer_generator.generate_answer(req.question, chunks)
