from fastapi import FastAPI, UploadFile, HTTPException, status, Request, Header
from fastapi.routing import APIRouter
from uuid import uuid4
from deps.cassandra_store import CassandraStore
from config import Settings
from schemas import MatchResponse
from pipeline.embedder import get_embedder
from deps.mongo_store import MongoStore
from deps.faiss_store import FaissStore
from deps.qdrant_store import QdrantStore
from pipeline.matcher import Matcher
import logging_conf

# Initialize app and config
app = FastAPI(
    title="Sereact Product Matching",
    description="API for product matching using vector similarity",
    version="0.1.0"
)
settings = Settings()
router = APIRouter()

# Dependency initialization
cassandra = CassandraStore(settings.CASSANDRA_HOST, settings.CASSANDRA_KEYSPACE)
mongo = MongoStore(settings.MONGO_URI, settings.MONGO_DB)  # For legacy data
embedder = get_embedder(settings)
vector_store = QdrantStore(settings) if settings.USE_QDRANT else FaissStore()
matcher = Matcher(vector_store, cassandra, embedder)

@app.middleware("http")
async def add_correlation_id(request: Request, call_next):
    corr_id = request.headers.get("X-Correlation-ID", str(uuid4()))
    response = await call_next(request)
    response.headers["X-Correlation-ID"] = corr_id
    return response

@router.get("/health", status_code=status.HTTP_200_OK)
def health_check():
    """Service health monitoring endpoint"""
    return {"status": "ok"}

@router.post("/index", status_code=status.HTTP_200_OK)
def build_index():
    """Trigger sample data indexing"""
    try:
        matcher.index_sample_data()
        return {"message": "Indexing completed successfully"}
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Indexing failed: {str(e)}"
        )

@router.post("/match", response_model=MatchResponse, status_code=status.HTTP_200_OK)
async def match_product(image: UploadFile):
    """Match uploaded image against product catalog"""
    try:
        # Validate input
        if not image.content_type.startswith('image/'):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Invalid file type, only images are accepted"
            )
            
        return matcher.match_bytes(await image.read())
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Matching failed: {str(e)}"
        )

app.include_router(router, prefix="/api/v1")
