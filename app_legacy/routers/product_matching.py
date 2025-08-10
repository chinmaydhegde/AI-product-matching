from uuid import uuid4

from fastapi import APIRouter, Header, Request, UploadFile

from app.schemas import ImageUpload, MatchResult
from app.services.matching_engine import MatchingEngine
from app.utils import handle_errors
from app.utils.logger import logger


router = APIRouter()


@router.post("/match", response_model=MatchResult)
@handle_errors
async def match_product(
    request: Request,
    image: UploadFile,
    x_correlation_id: str = Header(default_factory=lambda: str(uuid4())),
):
    """Product matching endpoint with structured logging and validation"""
    logger.info(
        "Request received",
        extra={
            "correlation_id": x_correlation_id,
            "endpoint": "match_product",
            "filename": image.filename,
            "content_type": image.content_type,
        },
    )

    validated_image = ImageUpload.validate_file(image)
    result = await MatchingEngine.process_image(validated_image)

    logger.info(
        "Request completed",
        extra={
            "correlation_id": x_correlation_id,
            "matches_count": len(result.matches),
            "processing_time": result.processing_time,
        },
    )

    return result
