from sentence_transformers import SentenceTransformer

class Embedder:
    def __init__(self, model_name="all-MiniLM-L6-v2"):
        self.model = SentenceTransformer(model_name)

    def embed_chunks(self, chunks):
        texts = [c["chunk_text"] for c in chunks]
        vectors = self.model.encode(texts, show_progress_bar=True)
        for chunk, vec in zip(chunks, vectors):
            chunk["embedding"] = vec
        return chunks
