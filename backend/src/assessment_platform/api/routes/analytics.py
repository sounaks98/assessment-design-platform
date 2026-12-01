from fastapi import APIRouter

router = APIRouter(prefix="/analytics", tags=["Analytics"])


@router.get("/")
async def placeholder() -> dict:
    return {
        "module": "analytics",
        "status": "placeholder",
        "message": "Analytics API is not implemented yet.",
    }
