from api.src.pipeline.matcher import Matcher
from api.src.deps.faiss_store import FaissStore
from api.src.deps.mongo_store import MongoStore
from api.src.deps.triton_client import TritonClient
import numpy as np
class FakeMongo(MongoStore):
    def __init__(self): pass
    def upsert_product(self, doc): pass
    def get_product(self, pid): return {}
m = Matcher(FaissStore(), FakeMongo(), TritonClient(None))
def test_idempotent_index_empty_ok():
    assert m.index_sample_data(root="does_not_exist") == 0
