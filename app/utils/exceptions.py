from fastapi import HTTPException
from typing import Dict, Any

class ServiceError(HTTPException):
    """Base exception for service-level errors"""
    
    def __init__(
        self,
        status_code: int,
        detail: str,
        context: Dict[str, Any] = None
    ):
        super().__init__(status_code=status_code, detail=detail)
        self.context = context or {}

class ModelServiceError(ServiceError):
    """Exception for model inference failures"""
    def __init__(self, detail: str, context: Dict[str, Any] = None):
        super().__init__(500, f"Model error: {detail}", context)

class VectorStoreError(ServiceError):
    """Exception for vector store operations"""
    def __init__(self, detail: str, context: Dict[str, Any] = None):
        super().__init__(503, f"Vector store error: {detail}", context)
