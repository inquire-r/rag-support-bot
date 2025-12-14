import uuid

def chunk_text(cleaned_pages: list, chunk_size: int = 1000, overlap: int = 200) -> list:
    chunks = []
    for page in cleaned_pages:
        text = page["text"]
        start = 0
        while start < len(text):
            end = start + chunk_size
            chunk = text[start:end]
            if chunk.strip():
                chunks.append({
                    "chunk_id": str(uuid.uuid4()),
                    "parent_url": page["url"],
                    "page_title": page["title"],
                    "chunk_text": chunk
                })
            start += chunk_size - overlap
    return chunks
