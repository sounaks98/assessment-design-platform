from fastapi import APIRouter

router = APIRouter(prefix="/quality", tags=["Quality Checks"])


@router.get("/")
async def placeholder() -> dict:
    return {
        "module": "quality",
        "status": "placeholder",
        "message": "Quality Checks API is not implemented yet.",
    }
