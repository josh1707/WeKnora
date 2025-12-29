from fastapi import APIRouter
from typing import Dict, Any

router = APIRouter()

@router.get("/info", response_model=Dict[str, Any])
async def get_system_info():
    """
    Get system information.
    """
    return {
        "version": "0.1.0",
        "description": "WeKnora API (Python Backend)"
    }
