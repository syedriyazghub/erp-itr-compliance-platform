from fastapi import APIRouter

router = APIRouter()

@router.get("/")
async def health_check():
    return {
        "status": "ok",
        "api": "ERP Integration Platform",
        "version": "1.0.0"
    }
