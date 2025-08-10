from typing import Optional

from pydantic import BaseSettings, Field


class Settings(BaseSettings):
    mongo_uri: str = Field(..., env="MONGO_URI")
    qdrant_url: str = Field(..., env="QDRANT_URL")
    triton_url: str = Field(..., env="TRITON_URL")
    embedding_model: str = Field(..., env="EMBEDDING_MODEL")
    search_threshold: float = Field(0.7, env="SEARCH_THRESHOLD")
    log_collection: str = Field("system_logs", env="LOG_COLLECTION")
    max_image_size: int = Field(5242880, env="MAX_IMAGE_SIZE")  # 5MB
    allowed_mime_types: str = Field(
        "image/jpeg,image/png,image/webp", env="ALLOWED_MIME_TYPES"
    )
    enable_faiss_fallback: bool = Field(True, env="ENABLE_FAISS_FALLBACK")

    class Config:
        env_file = ".env"


settings = Settings()
