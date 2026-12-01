from fastapi import APIRouter

router = APIRouter(prefix="/ai", tags=["AI Gateway"])


@router.get("/")
async def placeholder() -> dict:
    return {
        "module": "ai",
        "status": "placeholder",
        "message": "AI Gateway API is not implemented yet.",
    }
