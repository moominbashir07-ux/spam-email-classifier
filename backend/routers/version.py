from fastapi import APIRouter

router = APIRouter(prefix="/version", tags=["System"])

@router.get("/")
def get_version():
    return {
        "version": "1.0.0",
        "api_version": "v1",
        "model_version": "v1.0.0"
    }
