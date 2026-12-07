# LLM Serving – Ollama (Lesson 01)

## Mục tiêu

Serve LLM cục bộ trên Kubernetes bằng **Ollama**, CPU inference, namespace `ai-security-lab`.

## Thành phần

| Resource | Mục đích |
|----------|----------|
| Namespace | Cô lập lab |
| Deployment | Chạy Ollama |
| Service ClusterIP | Chỉ truy cập trong cluster |
| PVC | Lưu model weights |
| NetworkPolicy | Chỉ cho chat-api / lab clients |
| Job (post-install) | Pull model qua Ollama API |

## Model mặc định

- `granite3.3:2b`
- Fallback gợi ý: `granite3.1-moe:1b`, `granite3-dense:2b`

Xác minh tag thực tế trước khi deploy: https://ollama.com/library

## Sizing khởi đầu

| Resource | Request | Limit |
|----------|---------|-------|
| CPU | 4 | 8 |
| Memory | 4Gi | 8Gi |
| PVC | 20Gi | — |

Điều chỉnh theo allocatable thực tế. Không giả định GPU.

## Deploy (chỉ sau khi user xác nhận context)

```bash
# 1) Confirm context
kubectl config current-context
kubectl get nodes
kubectl get storageclass

# 2) Optional: set StorageClass in values
# persistence.storageClassName: <your-sc>

# 3) Render & apply
helm upgrade --install ollama ./platform/llm-serving/helm/ollama \
  --namespace ai-security-lab \
  --create-namespace

# 4) Watch
kubectl -n ai-security-lab get pods,svc,pvc,jobs
kubectl -n ai-security-lab logs job/ollama-pull-model
```

## Verify (read-only / lab)

```bash
kubectl -n ai-security-lab port-forward svc/ollama 11434:11434
curl http://127.0.0.1:11434/api/tags
curl http://127.0.0.1:11434/api/generate -d '{"model":"granite3.3:2b","prompt":"ping","stream":false}'
```

## Rollback / cleanup

```bash
helm uninstall ollama -n ai-security-lab
kubectl delete pvc -n ai-security-lab -l app.kubernetes.io/name=ollama
# or full lab cleanup:
# kubectl delete namespace ai-security-lab
```

## Security notes

- Không Ingress public.
- `automountServiceAccountToken: false`.
- NetworkPolicy giới hạn ingress.
- Model pull cần egress HTTPS tạm thời; harden thêm ở phase sau.
