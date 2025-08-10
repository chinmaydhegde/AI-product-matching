import hashlib, os, json
def content_hash(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()
def ensure_dir(p: str): os.makedirs(p, exist_ok=True)
