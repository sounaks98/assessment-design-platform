from fastapi import APIRouter

router = APIRouter(prefix="/papers", tags=["Paper Generation"])


@router.get("/")
async def placeholder() -> dict:
    return {
        "module": "papers",
        "status": "placeholder",
        "message": "Paper Generation API is not implemented yet.",
    }
