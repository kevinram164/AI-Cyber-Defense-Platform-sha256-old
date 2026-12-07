from __future__ import annotations

import logging
from contextlib import asynccontextmanager

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from starlette.exceptions import HTTPException as StarletteHTTPException

from app import __version__
from app.config import get_settings
from app.logging_config import configure_logging
from app.middleware import RequestContextMiddleware
from app.observability import setup_tracing
from app.routers import chat, health, metrics, models
from app.services.ollama_client import OllamaClient
from app.services.session_store import InMemorySessionStore

logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    settings = get_settings()
    configure_logging(settings.log_level)
    ollama = OllamaClient(settings.ollama_base_url, settings.request_timeout_seconds)
    app.state.settings = settings
    app.state.ollama = ollama
    app.state.session_store = InMemorySessionStore(max_messages=settings.max_history_messages)
    logger.info(
        "chat_api_started",
        extra={
            "request_id": "-",
            "version": __version__,
            "ollama_base_url": settings.ollama_base_url,
            "default_model": settings.default_model,
        },
    )
    try:
        yield
    finally:
        await ollama.aclose()
        logger.info("chat_api_stopped", extra={"request_id": "-"})


def create_app() -> FastAPI:
    settings = get_settings()
    app = FastAPI(
        title="Enterprise AI Cyber Defense - Chat API",
        version=__version__,
        lifespan=lifespan,
    )

    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],
        allow_credentials=False,
        allow_methods=["*"],
        allow_headers=["*"],
    )
    app.add_middleware(RequestContextMiddleware)
    setup_tracing(app, settings)

    app.include_router(health.router)
    app.include_router(models.router)
    app.include_router(chat.router)
    if settings.metrics_enabled:
        app.include_router(metrics.router)

    @app.middleware("http")
    async def limit_body_size(request: Request, call_next):
        content_length = request.headers.get("content-length")
        if content_length and int(content_length) > settings.max_request_bytes:
            return JSONResponse(
                status_code=413,
                content={
                    "detail": "Request body too large",
                    "request_id": request.headers.get("x-request-id", ""),
                },
            )
        return await call_next(request)

    @app.exception_handler(StarletteHTTPException)
    async def http_exception_handler(request: Request, exc: StarletteHTTPException):
        return JSONResponse(
            status_code=exc.status_code,
            content={
                "detail": exc.detail,
                "request_id": getattr(request.state, "request_id", ""),
            },
        )

    @app.exception_handler(RequestValidationError)
    async def validation_exception_handler(request: Request, exc: RequestValidationError):
        return JSONResponse(
            status_code=422,
            content={
                "detail": exc.errors(),
                "request_id": getattr(request.state, "request_id", ""),
            },
        )

    return app


app = create_app()
