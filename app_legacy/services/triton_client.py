from typing import List

import numpy as np
import tritonclient.grpc as grpcclient

from app.config import config
from app.utils.exceptions import ModelServiceError


class TritonClient:
    def __init__(self, url: str = config.triton_url):
        self.url = url
        self.client = grpcclient.InferenceServerClient(url=url)

    async def get_embeddings(self, image_data: bytes) -> List[float]:
        """Get multimodal embeddings for image data"""
        try:
            inputs = [grpcclient.InferInput("IMAGE_DATA", [1], "BYTES")]
            inputs[0].set_data_from_numpy(np.array([image_data]))
            response = self.client.infer(config.embedding_model, inputs)
            return response.as_numpy("EMBEDDINGS").tolist()
        except Exception as e:
            raise ModelServiceError(f"Triton inference failed: {str(e)}")
