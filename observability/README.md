# Observability – Lesson 01

## Mục tiêu

Thu thập tín hiệu tối thiểu để quan sát inference lab và chuẩn bị tích hợp Instana/OpenSearch sau này.

## Tín hiệu

| Signal | Nguồn | Ghi chú |
|--------|-------|---------|
| Logs | Chat API JSON logs | Có `request_id`; không log full prompt mặc định |
| Metrics | `/metrics` Prometheus | request count/duration, tokens, TTFT, tok/s |
| Traces | OpenTelemetry OTLP | Bật khi set `OTEL_EXPORTER_OTLP_ENDPOINT` |
| Security test events | Test runner JSON/MD reports | Evidence cho assessment |

## Correlation

- Client/UI và API dùng header `X-Request-ID`.
- Trace context W3C khi OTEL bật.
- Labels Kubernetes: `app.kubernetes.io/part-of=ai-security-lab`.

## Instana / OpenSearch

Lesson 01 **không** bắt buộc deploy stack mới nếu đã có observability an toàn trên cluster.

Thiết kế sẵn:

- Service name: `chat-api`
- Environment: `lab`
- Metrics path: `/metrics`
- OTLP HTTP exporter endpoint qua env

## Security notes

- Không ghi secret/prompt đầy đủ vào log/trace mặc định.
- Security test artifacts lưu dưới `reports/` (JSON bị gitignore).
