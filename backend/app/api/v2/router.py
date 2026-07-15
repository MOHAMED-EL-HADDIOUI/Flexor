"""API v2 Router — Future version with enhanced features."""
from fastapi import APIRouter

router = APIRouter()


@router.get("/status")
async def v2_status():
    return {"version": "2.0.0", "status": "active", "message": "v2 API is under development"}
