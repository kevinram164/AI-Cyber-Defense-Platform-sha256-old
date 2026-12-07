"""OpenTelemetry bootstrap for Lesson 01.

Safe no-op when OTEL endpoint is not configured.
Designed for later Instana / OpenSearch correlation via trace context.
"""

from __future__ import annotations

import logging

from app.config import Settings

logger = logging.getLogger(__name__)


def setup_tracing(app, settings: Settings) -> None:
    endpoint = settings.otel_exporter_otlp_endpoint
    if not endpoint:
        logger.info("otel_disabled", extra={"request_id": "-", "reason": "no endpoint configured"})
        return

    try:
        from opentelemetry import trace
        from opentelemetry.exporter.otlp.proto.http.trace_exporter import OTLPSpanExporter
        from opentelemetry.instrumentation.fastapi import FastAPIInstrumentor
        from opentelemetry.instrumentation.httpx import HTTPXClientInstrumentor
        from opentelemetry.sdk.resources import Resource
        from opentelemetry.sdk.trace import TracerProvider
        from opentelemetry.sdk.trace.export import BatchSpanProcessor

        resource = Resource.create(
            {
                "service.name": settings.app_name,
                "deployment.environment": settings.app_env,
            }
        )
        provider = TracerProvider(resource=resource)
        exporter = OTLPSpanExporter(endpoint=endpoint)
        provider.add_span_processor(BatchSpanProcessor(exporter))
        trace.set_tracer_provider(provider)
        FastAPIInstrumentor.instrument_app(app)
        HTTPXClientInstrumentor().instrument()
        logger.info("otel_enabled", extra={"request_id": "-", "endpoint": endpoint})
    except Exception as exc:  # noqa: BLE001
        logger.warning(
            "otel_setup_failed",
            extra={"request_id": "-", "error": str(exc)},
        )
