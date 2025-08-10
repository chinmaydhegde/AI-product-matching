from ..deps.triton_client import TritonClient
from ..config import Settings
def get_embedder(settings: Settings) -> TritonClient:
    return TritonClient(settings.TRITON_URL)
