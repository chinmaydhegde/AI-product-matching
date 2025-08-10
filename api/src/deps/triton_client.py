import numpy as np
import hashlib

class TritonClient:
    def __init__(self, url: str | None): 
        self.url = url

    def embed_image(self, b: bytes) -> np.ndarray:
        # Deterministic fallback embedding from bytes (works without real model)
        h = hashlib.sha256(b).digest()
        arr = np.frombuffer(h * 16, dtype=np.uint8)[:256].astype(np.float32)
        return arr / (np.linalg.norm(arr) + 1e-8)

    def embed_text(self, s: str) -> np.ndarray:
        h = hashlib.sha256(s.encode()).digest()
        arr = np.frombuffer(h * 16, dtype=np.uint8)[:256].astype(np.float32)
        return arr / (np.linalg.norm(arr) + 1e-8)
