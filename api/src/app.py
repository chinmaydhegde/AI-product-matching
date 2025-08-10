from fastapi import FastAPI, UploadFile, File
from .config import Settings
from .schemas import MatchResponse
from .pipeline.embedder import get_embedder
from .deps.mongo_store import MongoStore
from .deps.faiss_store import FaissStore
from .deps.qdrant_store import QdrantStore
from .pipeline.matcher import Matcher
from .logging_conf import setup_logging

app = FastAPI(title="Sereact Product Matching")
settings = Settings()
logger = setup_logging()
mongo = MongoStore(settings.MONGO_URI, settings.MONGO_DB)
vector = QdrantStore(settings) if settings.USE_QDRANT else FaissStore()
embedder = get_embedder(settings)
matcher = Matcher(vector, mongo, embedder)

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/index")
def index_products():
    count = matcher.index_sample_data()
    return {"indexed": count}

@app.post("/match", response_model=MatchResponse)
async def match(image: UploadFile = File(...)):
    content = await image.read()
    return matcher.match_bytes(content)
