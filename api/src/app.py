from fastapi import FastAPI
from config import Settings

app = FastAPI(title="Sereact Product Matching")
settings = Settings()

@app.get("/health")
def health():
    return {"status": "ok"}
