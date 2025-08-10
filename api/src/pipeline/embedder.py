from config import Settings
from deps.triton_client import TritonClient


def get_embedder(settings: Settings) -> TritonClient:
    return TritonClient(settings.TRITON_URL)
