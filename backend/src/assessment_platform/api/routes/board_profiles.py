from fastapi import APIRouter

router = APIRouter(prefix="/board_profiles", tags=["Board Profiles"])


@router.get("/")
async def placeholder() -> dict:
    return {
        "module": "board_profiles",
        "status": "placeholder",
        "message": "Board Profiles API is not implemented yet.",
    }
