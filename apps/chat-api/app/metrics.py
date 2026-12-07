from prometheus_client import Counter, Histogram, generate_latest, CONTENT_TYPE_LATEST

REQUEST_COUNT = Counter(
    "chat_api_requests_total",
    "Total HTTP requests",
    ["method", "path", "status"],
)

ERROR_COUNT = Counter(
    "chat_api_errors_total",
    "Total application errors",
    ["endpoint", "error_type"],
)

REQUEST_DURATION = Histogram(
    "chat_api_request_duration_seconds",
    "HTTP request duration",
    ["method", "path"],
    buckets=(0.05, 0.1, 0.25, 0.5, 1, 2, 5, 10, 30, 60, 120),
)

PROMPT_TOKENS = Counter(
    "chat_api_prompt_tokens_total",
    "Prompt tokens consumed",
    ["model"],
)

COMPLETION_TOKENS = Counter(
    "chat_api_completion_tokens_total",
    "Completion tokens consumed",
    ["model"],
)

TOTAL_TOKENS = Counter(
    "chat_api_tokens_total",
    "Total tokens consumed",
    ["model"],
)

INFERENCE_DURATION = Histogram(
    "chat_api_inference_duration_seconds",
    "Model inference duration",
    ["model", "endpoint"],
    buckets=(0.1, 0.25, 0.5, 1, 2, 5, 10, 30, 60, 120),
)

TTFT = Histogram(
    "chat_api_time_to_first_token_seconds",
    "Time to first token for streaming responses",
    ["model"],
    buckets=(0.05, 0.1, 0.25, 0.5, 1, 2, 5, 10, 30),
)

TOKENS_PER_SECOND = Histogram(
    "chat_api_tokens_per_second",
    "Observed completion tokens per second",
    ["model"],
    buckets=(1, 2, 5, 10, 20, 40, 80),
)


def metrics_payload() -> tuple[bytes, str]:
    return generate_latest(), CONTENT_TYPE_LATEST
