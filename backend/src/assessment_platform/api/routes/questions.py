from fastapi import APIRouter

router = APIRouter(prefix="/questions", tags=["Question Bank"])


@router.get("/")
async def placeholder() -> dict:
    return {
        "module": "questions",
        "status": "placeholder",
        "message": "Question Bank API is not implemented yet.",
    }
