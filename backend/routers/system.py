# system.py is primarily handled by health.py and metrics.py 
# This file is included for modularity if further system endpoints (e.g., config reload) are needed.
from fastapi import APIRouter

router = APIRouter(tags=["System"])

@router.get("/ping")
def ping():
    return {"ping": "pong"}
