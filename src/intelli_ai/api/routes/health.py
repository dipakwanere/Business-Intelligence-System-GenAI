from fastapi import APIRouter

router = APIRouter()


@router.get("/")
def health_check():
    return {
        "status": "healthy",
        "message": "Intelli AI API is running smoothly.",
        "service": "Intelli AI API",
        "stage": "bootstrap",
    }
