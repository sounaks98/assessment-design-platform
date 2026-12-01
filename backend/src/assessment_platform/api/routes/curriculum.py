from fastapi import APIRouter

router = APIRouter(prefix="/curriculum", tags=["Curriculum"])


@router.get("/")
async def placeholder() -> dict:
    return {
        "module": "curriculum",
        "status": "placeholder",
        "message": "Curriculum API is not implemented yet.",
    }
