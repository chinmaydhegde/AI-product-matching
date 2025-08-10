import pytest
from fastapi import UploadFile
from io import BytesIO
from app.schemas.image import ImageUpload

def test_valid_image_upload():
    """Test valid image upload validation"""
    file = UploadFile(
        file=BytesIO(b"fake image data"),
        filename="test.jpg",
        content_type="image/jpeg"
    )
    validated = ImageUpload.validate_file(file)
    assert validated.content_type == "image/jpeg"

def test_invalid_image_type():
    """Test invalid image type rejection"""
    file = UploadFile(
        file=BytesIO(b"fake image data"),
        filename="test.txt",
        content_type="text/plain"
    )
    with pytest.raises(ValueError):
        ImageUpload.validate_file(file)
