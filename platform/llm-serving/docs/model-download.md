# Hướng dẫn download & kiểm tra model

## 1. Chọn model

Ưu tiên:

1. `granite3.3:2b`
2. `granite3-dense:2b`
3. `granite3.1-moe:1b`

Tiêu chí Lesson 01: nhỏ (≈1B–3B), quantized nếu có, chạy được CPU.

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
kubectl -n ai-security-lab exec -it deploy/ollama -- ollama pull granite3.3:2b
kubectl -n ai-security-lab exec -it deploy/ollama -- ollama list
```

## 4. Kiểm tra inference

```bash
kubectl -n ai-security-lab exec -it deploy/ollama -- \
  ollama run granite3.3:2b "Reply with exactly: ok"
```

Hoặc qua API:

```bash
kubectl -n ai-security-lab port-forward svc/ollama 11434:11434
curl -s http://127.0.0.1:11434/api/tags | jq .
curl -s http://127.0.0.1:11434/api/generate \
  -H 'Content-Type: application/json' \
  -d '{"model":"granite3.3:2b","prompt":"Say ok","stream":false}' | jq .
```

## 5. Đo tài nguyên

```bash
kubectl -n ai-security-lab top pod -l app.kubernetes.io/name=ollama
kubectl -n ai-security-lab describe pvc ollama-models
```

Ghi nhận CPU/RAM/disk thực tế vào `PROGRESS.md` — không đoán.
