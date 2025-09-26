from typing import Optional

from fastapi import APIRouter, Depends, Query
from pydantic import BaseModel

from ..auth.dependencies import get_current_active_user
from ..models import User
from .service import get_outfit_with_fallback


class OutfitResponse(BaseModel):
    city: str
    temperature_c: float
    conditions: str
    recommendation: str
    source: str


router = APIRouter()


@router.get("/outfit", response_model=OutfitResponse)
async def recommend_outfit(
    city: Optional[str] = Query("Berlin", max_length=60),
    _: User = Depends(get_current_active_user),
) -> OutfitResponse:
    """Return an outfit recommendation based on the current weather."""
    payload = await get_outfit_with_fallback(city or "Berlin")
    return OutfitResponse(**payload)
