from pydantic import BaseSettings, Field
from typing import Optional

class Settings(BaseSettings):
    mongo_uri: str = Field("mongodb://root:example@localhost:27017", env="MONGO_URI")
    qdrant_url: str = Field("http://localhost:6333", env="QDRANT_URL")
    triton_url: str = Field("localhost:8001", env="TRITON_URL")
    embedding_model: str = Field("clip", env="EMBEDDING_MODEL")
    search_threshold: float = Field(0.7, env="SEARCH_THRESHOLD")
    log_collection: str = Field("system_logs", env="LOG_COLLECTION")
    
    class Config:
        env_file = ".env"

settings = Settings()
