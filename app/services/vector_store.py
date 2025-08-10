from typing import List, Optional, Dict
import faiss
from qdrant_client import QdrantClient
from app.config import config
from app.utils.exceptions import VectorStoreError

class VectorStore:
    def __init__(self, url: str = config.qdrant_url):
        self.use_qdrant = "localhost" not in url
        self.client = QdrantClient(url) if self.use_qdrant else None
        self.faiss_index = faiss.IndexFlatL2(512) if not self.use_qdrant else None

    async def connect(self):
        """Initialize connection for Qdrant client"""
        if self.use_qdrant:
            try:
                await self.client.get_collections()
            except Exception as e:
                raise VectorStoreError(f"Qdrant connection failed: {str(e)}")

    async def search(self, vector: List[float], top_k: int = 5) -> List[Dict]:
        """Search for similar vectors"""
        if self.use_qdrant:
            return await self.client.search(
                collection_name="products",
                query_vector=vector,
                top=top_k
            )
        else:
            distances, indices = self.faiss_index.search(vector, top_k)
            return [{"id": int(idx), "score": float(dist)} 
                   for dist, idx in zip(distances[0], indices[0])]
