cat > api/src/config.py <<'PY'
from typing import List, Optional
from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    # core
    APP_ENV: str = "local"
    PORT: int = 8080

    # data stores
    MONGO_URI: str = "mongodb://localhost:27017"
    MONGO_DB: str = "sereact"
    QDRANT_URL: str = "http://localhost:6333"
    QDRANT_COLLECTION: str = "products"
    USE_QDRANT: bool = False
    CASSANDRA_HOST: str = "localhost"
    CASSANDRA_KEYSPACE: str = "sereact"

    # models
    TRITON_URL: Optional[str] = None
    EMBEDDING_MODEL: str = "clip-vit-base-patch32"

    # extras (match whatever your .env may contain)
    SEARCH_THRESHOLD: float = 0.7
    LOG_COLLECTION: str = "system_logs"
    MAX_IMAGE_SIZE: int = 5_242_880
    ALLOWED_MIME_TYPES: List[str] = ["image/jpeg", "image/png", "image/webp"]
    ENABLE_FAISS_FALLBACK: bool = True
    DEBUG: bool = False

    # read .env and IGNORE any other surprise keys
    model_config = SettingsConfigDict(
        env_file=".env",
        extra="ignore",
        case_sensitive=False,
    )
PY
