from fastapi import HTTPException
from fastapi.responses import JSONResponse
from fastapi.routing import APIRouter

from app.services import GraphitiService

router = APIRouter(prefix="/health", tags=["Health"])


@router.get("")
async def health_check():
    return {
        "status": "ok",
        "service": "graphrag-kb-api",
    }


@router.get("/graph")
async def graph_check():
    if GraphitiService.graphiti is None:
        return JSONResponse(
            {"status": "failed", "detail": "GraphitiService not initialized"},
            status_code=503,
        )

    return JSONResponse({"status": "ok", "service": "GraphitiService"}, status_code=200)
