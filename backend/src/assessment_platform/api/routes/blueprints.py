from fastapi import APIRouter

router = APIRouter(prefix="/blueprints", tags=["Blueprint Engine"])


@router.get("/")
async def placeholder() -> dict:
    return {
        "module": "blueprints",
        "status": "placeholder",
        "message": "Blueprint Engine API is not implemented yet.",
    }
