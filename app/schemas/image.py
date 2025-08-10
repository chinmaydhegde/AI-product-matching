from fastapi import UploadFile
from pydantic import BaseModel, Field
from typing import Optional
import re

class ImageUpload(BaseModel):
    """Validated image upload schema"""
    content: bytes
    content_type: str
    filename: str
    
    @classmethod
    def validate_file(cls, file: UploadFile) -> "ImageUpload":
        """Validate file type and size"""
        if not re.match(r'^image/(jpeg|png|webp)$', file.content_type):
            raise ValueError("Invalid image format. Only JPEG, PNG and WebP allowed")
            
        if len(file.file.read()) > 5 * 1024 * 1024:  # 5MB
            raise ValueError("File size exceeds 5MB limit")
            
        return cls(
            content=file.file.read(),
            content_type=file.content_type,
            filename=file.filename
        )
