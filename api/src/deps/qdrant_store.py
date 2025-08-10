from qdrant_client import QdrantClient
from qdrant_client.models import Distance, VectorParams, PointStruct
import numpy as np

class QdrantStore:
    def __init__(self, settings):
        self.client = QdrantClient(url=settings.QDRANT_URL)
        self.collection = settings.QDRANT_COLLECTION
        try:
            self.client.get_collection(self.collection)
        except:
            self.client.recreate_collection(
                collection_name=self.collection,
                vectors_config=VectorParams(size=256, distance=Distance.COSINE)
            )

    def upsert(self, product_id: str, vec: np.ndarray):
        self.client.upsert(
          collection_name=self.collection,
          points=[PointStruct(id=product_id, vector=vec.tolist(), payload={})]
        )

    def search(self, vec: np.ndarray, k: int = 1):
        res = self.client.search(self.collection, query_vector=vec.tolist(), limit=k)
        return [(str(p.id), float(p.score)) for p in res]
