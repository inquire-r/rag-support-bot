import faiss
import numpy as np

class VectorStore:
    def __init__(self, dim):
        self.index = faiss.IndexFlatL2(dim)
        self.metadata = []

    def add(self, vectors, metadata):
        self.index.add(np.array(vectors).astype("float32"))
        self.metadata.extend(metadata)

    def search(self, query_vector, top_k=5):
        distances, indices = self.index.search(
            np.array([query_vector]).astype("float32"), top_k
        )
        return [self.metadata[i] for i in indices[0] if i < len(self.metadata)]
