from fastapi import APIRouter

router = APIRouter(prefix="/answer_keys", tags=["Answer Keys"])


@router.get("/")
async def placeholder() -> dict:
    return {
        "module": "answer_keys",
        "status": "placeholder",
        "message": "Answer Keys API is not implemented yet.",
    }
