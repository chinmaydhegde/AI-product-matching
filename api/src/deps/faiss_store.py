import numpy as np
import faiss

class FaissStore:
    def __init__(self, dim: int = 256):
        self.dim = dim
        self.index = faiss.IndexFlatIP(dim)
        self.ids: list[str] = []

    def upsert(self, product_id: str, vec: np.ndarray):
        vec = vec.reshape(1, -1).astype("float32")
        self.index.add(vec)
        self.ids.append(product_id)

    def search(self, vec: np.ndarray, k: int = 1):
        vec = vec.reshape(1, -1).astype("float32")
        D, I = self.index.search(vec, k)
        if I[0][0] == -1:
            return []
        return [(self.ids[i], float(D[0][j])) for j,i in enumerate(I[0])]
