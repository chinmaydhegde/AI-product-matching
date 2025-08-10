from fastapi import APIRouter, UploadFile, HTTPException
from app.services.matching_engine import MatchingEngine
from app.schemas import MatchResult
from app.utils import handle_errors

router = APIRouter()

@router.post("/match", response_model=MatchResult)
@handle_errors
async def match_product(image: UploadFile):
    """Main product matching endpoint"""
    return await MatchingEngine.process_image(image)
