from fastapi import APIRouter

router = APIRouter(prefix="/workflow", tags=["Workflow"])


@router.get("/")
async def placeholder() -> dict:
    return {
        "module": "workflow",
        "status": "placeholder",
        "message": "Workflow API is not implemented yet.",
    }
