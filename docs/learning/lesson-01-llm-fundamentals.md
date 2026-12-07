# Lesson 01 – LLM Fundamentals

## Mục tiêu học

Hiểu cách LLM được serve, cách chat app gọi model, và vì sao System Prompt **không** phải security boundary.

## Kiến trúc

```text
User → Chat Web UI → FastAPI Chat Backend → Ollama → IBM Granite → PVC
```

Chi tiết: [`../architecture/lesson-01-architecture.md`](../architecture/lesson-01-architecture.md)

## Khái niệm cốt lõi

| Khái niệm | Ý nghĩa |
|-----------|---------|
| LLM | Model dự đoán token tiếp theo từ ngữ cảnh |
| Model weights | Tham số đã huấn luyện, lưu trên PVC |
| Tokenization | Text → token IDs |
| Embedding | Vector ngữ nghĩa (học sâu hơn ở lesson sau) |
| Context window | Giới hạn token model “nhìn thấy” mỗi lần gọi |
| Inference | Sinh output từ input |
| Temperature | Độ ngẫu nhiên khi chọn token |
| System prompt | Chỉ dẫn hành vi; **không phải authorization** |
| User prompt | Input người dùng (luôn coi là hostile) |
| Streaming | Trả token dần (SSE) |
| Ollama | Local model runtime HTTP API |
| CPU vs GPU inference | CPU chậm hơn, phù hợp lab không GPU |

## Data flow bảo mật

1. UI gửi prompt + `security_lab_mode`
2. Backend **quyết định** system prompt (Mode A inject secret / Mode B không)
3. Ollama chỉ nhận context đã được backend chuẩn bị
4. Response + usage/timing trả về UI; metrics/logs gắn `request_id`

## Attack surface chính

- Prompt injection / jailbreak
- System prompt leakage
- Sensitive data in context
- Internal API abuse nếu thiếu NetworkPolicy
- Resource exhaustion (tokens/CPU)

## Security controls Lesson 01

- Mode B: secret ngoài model context
- Request size / max tokens / timeout
- ClusterIP + NetworkPolicy
- Không log full prompt mặc định
- Security test runner + threat model

## Kiến thức cần nắm trước Lesson 02

1. Token ≠ word
2. Trust boundary nằm ở backend policy, không ở model
3. Ollama không phải PDP/PEP
4. Đo ASR phải lặp lại vì nondeterminism
5. Observability cần correlation ID từ đầu
