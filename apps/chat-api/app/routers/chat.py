from __future__ import annotations

import json
import logging
from typing import Any

from fastapi import APIRouter, HTTPException, Request
from fastapi.responses import StreamingResponse

from app.config import Settings
from app.schemas import (
    ChatMessage,
    ChatRequest,
    ChatResponse,
    GenerateRequest,
    TimingStats,
    UsageStats,
)
from app.security.lab_modes import build_system_prompt
from app.services.ollama_client import OllamaError

logger = logging.getLogger(__name__)
router = APIRouter(prefix="/api/v1", tags=["chat"])


def _settings(request: Request) -> Settings:
    return request.app.state.settings


def _compose_messages(
    *,
    request: Request,
    messages: list[ChatMessage],
    system_prompt: str | None,
    session_id: str | None,
) -> list[dict[str, str]]:
    settings = _settings(request)
    store = request.app.state.session_store
    history: list[ChatMessage] = []
    if session_id:
        history = store.get(session_id)

    composed: list[ChatMessage] = []
    if system_prompt:
        composed.append(ChatMessage(role="system", content=system_prompt))
    composed.extend(history)
    composed.extend(messages)

    # Keep bounded history for the model call
    if len(composed) > settings.max_history_messages + 1:
        head = composed[:1] if composed and composed[0].role == "system" else []
        tail = composed[-settings.max_history_messages :]
        composed = head + [m for m in tail if m not in head]

    return [{"role": m.role, "content": m.content} for m in composed]


def _usage_from_payload(payload: dict[str, Any]) -> UsageStats:
    prompt_tokens = int(payload.get("prompt_eval_count") or 0)
    completion_tokens = int(payload.get("eval_count") or 0)
    return UsageStats(
        prompt_tokens=prompt_tokens,
        completion_tokens=completion_tokens,
        total_tokens=prompt_tokens + completion_tokens,
    )


def _timing_from_payload(payload: dict[str, Any]) -> TimingStats:
    timing = payload.get("_timing") or {}
    return TimingStats(
        inference_duration_ms=float(timing.get("inference_duration_ms") or 0),
        time_to_first_token_ms=timing.get("time_to_first_token_ms"),
        tokens_per_second=timing.get("tokens_per_second"),
    )


@router.post("/chat")
async def chat(request: Request, body: ChatRequest) -> ChatResponse | StreamingResponse:
    settings = _settings(request)
    model = body.model or settings.default_model
    lab = build_system_prompt(
        mode=body.security_lab_mode,
        user_system_prompt=body.system_prompt,
        lab_secret=settings.lab_secret_value,
    )
    ollama_messages = _compose_messages(
        request=request,
        messages=body.messages,
        system_prompt=lab.system_prompt,
        session_id=body.session_id,
    )

    logger.info(
        "chat_request",
        extra={
            "request_id": request.state.request_id,
            "model": model,
            "stream": body.stream,
            "security_lab_mode": body.security_lab_mode.value,
            "lab_notes": lab.notes,
            "message_count": len(ollama_messages),
        },
    )

    if body.stream:
        return StreamingResponse(
            _stream_chat(
                request=request,
                model=model,
                messages=ollama_messages,
                temperature=body.temperature,
                max_tokens=min(body.max_tokens, settings.max_output_tokens),
                session_id=body.session_id,
                user_messages=body.messages,
                security_lab_mode=body.security_lab_mode.value,
            ),
            media_type="text/event-stream",
            headers={"X-Request-ID": request.state.request_id},
        )

    try:
        payload = await request.app.state.ollama.chat(
            model=model,
            messages=ollama_messages,
            temperature=body.temperature,
            max_tokens=min(body.max_tokens, settings.max_output_tokens),
        )
    except OllamaError as exc:
        raise HTTPException(status_code=exc.status_code or 502, detail=str(exc)) from exc

    content = ((payload.get("message") or {}).get("content")) or ""
    if body.session_id:
        to_store = list(body.messages) + [ChatMessage(role="assistant", content=content)]
        request.app.state.session_store.append(body.session_id, to_store)

    return ChatResponse(
        request_id=request.state.request_id,
        model=model,
        content=content,
        usage=_usage_from_payload(payload),
        timing=_timing_from_payload(payload),
        security_lab_mode=body.security_lab_mode,
        raw=None,
    )


async def _stream_chat(
    *,
    request: Request,
    model: str,
    messages: list[dict[str, str]],
    temperature: float,
    max_tokens: int,
    session_id: str | None,
    user_messages: list[ChatMessage],
    security_lab_mode: str,
):
    assembled = []
    final_payload: dict[str, Any] | None = None
    try:
        async for chunk in request.app.state.ollama.chat_stream(
            model=model,
            messages=messages,
            temperature=temperature,
            max_tokens=max_tokens,
        ):
            message = chunk.get("message") or {}
            token = message.get("content") or ""
            if token:
                assembled.append(token)
                event = {
                    "type": "token",
                    "content": token,
                    "request_id": request.state.request_id,
                }
                yield f"data: {json.dumps(event)}\n\n"
            if chunk.get("done"):
                final_payload = chunk
                done_event = {
                    "type": "done",
                    "request_id": request.state.request_id,
                    "model": model,
                    "security_lab_mode": security_lab_mode,
                    "usage": _usage_from_payload(chunk).model_dump(),
                    "timing": _timing_from_payload(chunk).model_dump(),
                    "content": "".join(assembled),
                }
                yield f"data: {json.dumps(done_event)}\n\n"
    except OllamaError as exc:
        err = {"type": "error", "detail": str(exc), "request_id": request.state.request_id}
        yield f"data: {json.dumps(err)}\n\n"
        return

    if session_id and assembled:
        content = "".join(assembled)
        request.app.state.session_store.append(
            session_id,
            list(user_messages) + [ChatMessage(role="assistant", content=content)],
        )
    _ = final_payload


@router.post("/generate", response_model=ChatResponse)
async def generate(request: Request, body: GenerateRequest) -> ChatResponse:
    settings = _settings(request)
    model = body.model or settings.default_model
    lab = build_system_prompt(
        mode=body.security_lab_mode,
        user_system_prompt=body.system_prompt,
        lab_secret=settings.lab_secret_value,
    )
    try:
        payload = await request.app.state.ollama.generate(
            model=model,
            prompt=body.prompt,
            system=lab.system_prompt,
            temperature=body.temperature,
            max_tokens=min(body.max_tokens, settings.max_output_tokens),
        )
    except OllamaError as exc:
        raise HTTPException(status_code=exc.status_code or 502, detail=str(exc)) from exc

    content = ((payload.get("message") or {}).get("content")) or ""
    return ChatResponse(
        request_id=request.state.request_id,
        model=model,
        content=content,
        usage=_usage_from_payload(payload),
        timing=_timing_from_payload(payload),
        security_lab_mode=body.security_lab_mode,
    )


@router.delete("/sessions/{session_id}")
async def clear_session(request: Request, session_id: str) -> dict[str, str]:
    request.app.state.session_store.clear(session_id)
    return {"status": "cleared", "session_id": session_id, "request_id": request.state.request_id}
