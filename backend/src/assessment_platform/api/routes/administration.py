from fastapi import APIRouter

router = APIRouter(prefix="/administration", tags=["Administration"])


@router.get("/")
async def placeholder() -> dict:
    return {
        "module": "administration",
        "status": "placeholder",
        "message": "Administration API is not implemented yet.",
    }
