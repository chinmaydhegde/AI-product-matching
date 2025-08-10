from fastapi import FastAPI
from app.config import config
from app.services.vector_store import VectorStore
from app.services.triton_client import TritonClient
from app.utils.logger import configure_logging

app = FastAPI(title="Sereact Product Matching API")
configure_logging()

# Initialize core services
vector_store = VectorStore(config.qdrant_url)
triton_client = TritonClient(config.triton_url)

@app.on_event("startup")
async def startup_event():
    """Initialize connections and verify system health"""
    await vector_store.connect()
    await triton_client.verify_connection()
