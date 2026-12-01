from fastapi import APIRouter

router = APIRouter(prefix="/auth", tags=["Authentication"])


@router.get("/")
async def placeholder() -> dict:
    return {
        "module": "auth",
        "status": "placeholder",
        "message": "Authentication API is not implemented yet.",
    }
