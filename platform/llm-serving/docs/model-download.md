# Hướng dẫn download & kiểm tra model

## 1. Chọn model

Ưu tiên:

1. `qwen2.5:3b` (default Lesson 01 — CPU-friendly, ~3B, tốt tiếng Việt)
2. `qwen2.5:1.5b` (nếu 3B quá chậm trên Xeon)
3. `llama3.2:3b` (fallback tiếng Anh / ecosystem Meta)

Tiêu chí Lesson 01: nhỏ (≈1B–3B), quantized nếu có, chạy được CPU. Không dùng IBM Granite trong lab này.

## 2. Pull qua Job Helm

Job `ollama-pull-model` chạy sau `helm install/upgrade` và gọi:

`POST /api/pull` với body `{"name":"<model>"}`.

Theo dõi:

```bash
kubectl -n ai-security-lab get jobs
kubectl -n ai-security-lab logs -f job/ollama-pull-model
```

## 3. Pull thủ công (nếu Job lỗi)

```bash
kubectl -n ai-security-lab exec -it deploy/ollama -- ollama pull qwen2.5:3b
kubectl -n ai-security-lab exec -it deploy/ollama -- ollama list
```

## 4. Kiểm tra inference

```bash
kubectl -n ai-security-lab exec -it deploy/ollama -- \
  ollama run qwen2.5:3b "Reply with exactly: ok"
```

Hoặc qua API:

```bash
kubectl -n ai-security-lab port-forward svc/ollama 11434:11434
curl -s http://127.0.0.1:11434/api/tags | jq .
curl -s http://127.0.0.1:11434/api/generate \
  -H 'Content-Type: application/json' \
  -d '{"model":"qwen2.5:3b","prompt":"Say ok","stream":false}' | jq .
```

## 5. Đo tài nguyên

```bash
kubectl -n ai-security-lab top pod -l app.kubernetes.io/name=ollama
kubectl -n ai-security-lab describe pvc ollama-models
```

Ghi nhận CPU/RAM/disk thực tế vào `PROGRESS.md` — không đoán.
