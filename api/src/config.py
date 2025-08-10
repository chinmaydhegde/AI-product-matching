from pydantic_settings import BaseSettings
class Settings(BaseSettings):
    APP_ENV: str = "local"
    PORT: int = 8080
    MONGO_URI: str = "mongodb://mongo:27017"
    MONGO_DB: str = "sereact"
    QDRANT_URL: str = "http://qdrant:6333"
    QDRANT_COLLECTION: str = "products"
    USE_QDRANT: bool = False
    CASSANDRA_HOST: str = "cassandra"
    CASSANDRA_KEYSPACE: str = "sereact"
    TRITON_URL: str | None = None
    EMBEDDING_MODEL: str = "clip-vit-base-patch32"
    class Config: env_file = ".env"
