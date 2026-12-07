from fastapi import APIRouter, Request
from fastapi.responses import JSONResponse

router = APIRouter(tags=["health"])


@router.get("/healthz")
async def healthz(request: Request) -> dict[str, str]:
    return {"status": "ok", "request_id": getattr(request.state, "request_id", "")}


@router.get("/readyz")
async def readyz(request: Request) -> JSONResponse:
    ollama = request.app.state.ollama
    ready = await ollama.health()
    payload = {
        "status": "ready" if ready else "not_ready",
        "ollama": ready,
        "request_id": getattr(request.state, "request_id", ""),
    }
    return JSONResponse(status_code=200 if ready else 503, content=payload)
