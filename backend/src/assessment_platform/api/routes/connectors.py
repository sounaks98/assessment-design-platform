from fastapi import APIRouter

router = APIRouter(prefix="/connectors", tags=["Connectors"])


@router.get("/")
async def placeholder() -> dict:
    return {
        "module": "connectors",
        "status": "placeholder",
        "message": "Connectors API is not implemented yet.",
    }
