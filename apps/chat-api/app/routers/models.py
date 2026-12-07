from fastapi import APIRouter, Request

from app.schemas import ModelInfo, ModelsResponse

router = APIRouter(prefix="/api/v1", tags=["models"])


@router.get("/models", response_model=ModelsResponse)
async def list_models(request: Request) -> ModelsResponse:
    ollama = request.app.state.ollama
    raw_models = await ollama.list_models()
    models = [
        ModelInfo(
            name=item.get("name", ""),
            size=item.get("size"),
            digest=item.get("digest"),
            modified_at=item.get("modified_at"),
        )
        for item in raw_models
    ]
    return ModelsResponse(request_id=request.state.request_id, models=models)
