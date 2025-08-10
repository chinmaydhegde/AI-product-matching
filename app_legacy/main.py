from uuid import uuid4

from fastapi import FastAPI, Request

from app.config import config
from app.services.triton_client import TritonClient
from app.services.vector_store import VectorStore
from app.utils.logger import configure_logging


app = FastAPI(title="Sereact Product Matching API")
configure_logging()


@app.middleware("http")
async def add_correlation_id(request: Request, call_next):
    """Add correlation ID to requests for tracing"""
    correlation_id = request.headers.get("X-Correlation-ID", str(uuid4()))
    request.state.correlation_id = correlation_id

    response = await call_next(request)
    response.headers["X-Correlation-ID"] = correlation_id
    return response


# Initialize core services
vector_store = VectorStore(config.qdrant_url)
triton_client = TritonClient(config.triton_url)


@app.on_event("startup")
async def startup_event():
    """Initialize connections and verify system health"""
    await vector_store.connect()
    await triton_client.verify_connection()
