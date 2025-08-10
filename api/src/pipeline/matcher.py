import json
import os
from datetime import datetime

import numpy as np
from deps.faiss_store import FaissStore
from deps.mongo_store import MongoStore
from schemas import MatchItem, MatchResponse


class Matcher:
    def __init__(self, vector_store: FaissStore, mongo: MongoStore, embedder):
        self.vs = vector_store
        self.mongo = mongo
        self.embedder = embedder

    def index_sample_data(self, root: str = "data/sample_catalog"):
        """Index both visual and textual embeddings for sample products"""
        # Log indexing operation
        self.mongo.log({
            "operation": "indexing_start",
            "samples_source": root,
            "timestamp": datetime.now().isoformat()
        })
        meta_path = os.path.join(root, "products.json")
        if not os.path.exists(meta_path):
            return 0
        with open(meta_path) as f:
            items = json.load(f)
        count = 0
        for it in items:
            with open(os.path.join(root, it["image_path"]), "rb") as im:
                vec = self.embedder.embed_image(im.read())
            self.vs.upsert(it["product_id"], vec)
            self.mongo.upsert_product(it)
            count += 1
        return count

    def match_bytes(self, content: bytes) -> MatchResponse:
        q = self.embedder.embed_image(content)
        hits = self.vs.search(q, k=1)
        if not hits:
            return MatchResponse(best=MatchItem(product_id="", score=0.0))
        pid, score = hits[0]
        return MatchResponse(best=MatchItem(product_id=pid, score=score))
