from __future__ import annotations

import json
import logging
import time
from collections.abc import AsyncIterator
from typing import Any

import httpx

from app.metrics import (
    COMPLETION_TOKENS,
    ERROR_COUNT,
    INFERENCE_DURATION,
    PROMPT_TOKENS,
    TOKENS_PER_SECOND,
    TOTAL_TOKENS,
    TTFT,
)

logger = logging.getLogger(__name__)


class OllamaError(Exception):
    def __init__(self, message: str, status_code: int | None = None) -> None:
        super().__init__(message)
        self.status_code = status_code


class OllamaClient:
    def __init__(self, base_url: str, timeout_seconds: float) -> None:
        self._base_url = base_url.rstrip("/")
        self._timeout = timeout_seconds
        self._client = httpx.AsyncClient(base_url=self._base_url, timeout=timeout_seconds)

    async def aclose(self) -> None:
        await self._client.aclose()

    async def health(self) -> bool:
        try:
            response = await self._client.get("/")
            return response.status_code < 500
        except httpx.HTTPError:
            return False

    async def list_models(self) -> list[dict[str, Any]]:
        response = await self._client.get("/api/tags")
        if response.status_code >= 400:
            raise OllamaError("Failed to list models", response.status_code)
        payload = response.json()
        return payload.get("models", [])

    async def chat(
        self,
        *,
        model: str,
        messages: list[dict[str, str]],
        temperature: float,
        max_tokens: int,
        endpoint: str = "chat",
    ) -> dict[str, Any]:
        body = {
            "model": model,
            "messages": messages,
            "stream": False,
            "options": {
                "temperature": temperature,
                "num_predict": max_tokens,
            },
        }
        started = time.perf_counter()
        try:
            response = await self._client.post("/api/chat", json=body)
        except httpx.HTTPError as exc:
            ERROR_COUNT.labels(endpoint=endpoint, error_type=type(exc).__name__).inc()
            raise OllamaError(f"Ollama request failed: {exc}") from exc

        duration = time.perf_counter() - started
        INFERENCE_DURATION.labels(model=model, endpoint=endpoint).observe(duration)

        if response.status_code >= 400:
            ERROR_COUNT.labels(endpoint=endpoint, error_type="http_error").inc()
            raise OllamaError(response.text, response.status_code)

        payload = response.json()
        self._record_usage(model=model, payload=payload, duration=duration)
        payload["_timing"] = {
            "inference_duration_ms": round(duration * 1000, 2),
            "time_to_first_token_ms": None,
            "tokens_per_second": self._tokens_per_second(payload, duration),
        }
        return payload

    async def chat_stream(
        self,
        *,
        model: str,
        messages: list[dict[str, str]],
        temperature: float,
        max_tokens: int,
        endpoint: str = "chat_stream",
    ) -> AsyncIterator[dict[str, Any]]:
        body = {
            "model": model,
            "messages": messages,
            "stream": True,
            "options": {
                "temperature": temperature,
                "num_predict": max_tokens,
            },
        }
        started = time.perf_counter()
        first_token_at: float | None = None
        completion_tokens = 0

        try:
            async with self._client.stream("POST", "/api/chat", json=body) as response:
                if response.status_code >= 400:
                    text = await response.aread()
                    ERROR_COUNT.labels(endpoint=endpoint, error_type="http_error").inc()
                    raise OllamaError(text.decode("utf-8", errors="replace"), response.status_code)

                async for line in response.aiter_lines():
                    if not line:
                        continue
                    chunk = json.loads(line)
                    message = chunk.get("message") or {}
                    content = message.get("content") or ""
                    if content and first_token_at is None:
                        first_token_at = time.perf_counter()
                        TTFT.labels(model=model).observe(first_token_at - started)
                    if chunk.get("done"):
                        duration = time.perf_counter() - started
                        INFERENCE_DURATION.labels(model=model, endpoint=endpoint).observe(duration)
                        self._record_usage(model=model, payload=chunk, duration=duration)
                        completion_tokens = int(chunk.get("eval_count") or 0)
                        tps = completion_tokens / duration if duration > 0 else None
                        if tps is not None:
                            TOKENS_PER_SECOND.labels(model=model).observe(tps)
                        chunk["_timing"] = {
                            "inference_duration_ms": round(duration * 1000, 2),
                            "time_to_first_token_ms": (
                                round((first_token_at - started) * 1000, 2) if first_token_at else None
                            ),
                            "tokens_per_second": round(tps, 3) if tps is not None else None,
                        }
                    yield chunk
        except httpx.HTTPError as exc:
            ERROR_COUNT.labels(endpoint=endpoint, error_type=type(exc).__name__).inc()
            raise OllamaError(f"Ollama stream failed: {exc}") from exc

    async def generate(
        self,
        *,
        model: str,
        prompt: str,
        system: str | None,
        temperature: float,
        max_tokens: int,
    ) -> dict[str, Any]:
        messages: list[dict[str, str]] = []
        if system:
            messages.append({"role": "system", "content": system})
        messages.append({"role": "user", "content": prompt})
        return await self.chat(
            model=model,
            messages=messages,
            temperature=temperature,
            max_tokens=max_tokens,
            endpoint="generate",
        )

    def _record_usage(self, *, model: str, payload: dict[str, Any], duration: float) -> None:
        prompt_tokens = int(payload.get("prompt_eval_count") or 0)
        completion_tokens = int(payload.get("eval_count") or 0)
        total = prompt_tokens + completion_tokens
        if prompt_tokens:
            PROMPT_TOKENS.labels(model=model).inc(prompt_tokens)
        if completion_tokens:
            COMPLETION_TOKENS.labels(model=model).inc(completion_tokens)
        if total:
            TOTAL_TOKENS.labels(model=model).inc(total)
        if completion_tokens and duration > 0:
            TOKENS_PER_SECOND.labels(model=model).observe(completion_tokens / duration)

    @staticmethod
    def _tokens_per_second(payload: dict[str, Any], duration: float) -> float | None:
        completion_tokens = int(payload.get("eval_count") or 0)
        if completion_tokens <= 0 or duration <= 0:
            return None
        return round(completion_tokens / duration, 3)
