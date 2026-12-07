# Lesson 01 – Troubleshooting

> Khung vận hành. Bổ sung theo evidence thực tế khi deploy.

## Checklist nhanh

| Triệu chứng | Hướng kiểm tra |
|-------------|----------------|
| Pod Ollama Pending | CPU/RAM requests, PVC, StorageClass |
| Model chưa sẵn sàng | logs Ollama, dung lượng PVC, lệnh pull model |
| Backend `/readyz` fail | kết nối tới Ollama Service, DNS, NetworkPolicy |
| Streaming bị ngắt | timeout proxy/client, probe settings |
| UI không gọi được API | Service name, CORS, env config |

## Thu thập evidence

- `kubectl -n ai-security-lab get pods,svc,pvc`
- `kubectl -n ai-security-lab describe pod <name>`
- `kubectl -n ai-security-lab logs <name>`
- Backend metrics `/metrics` (sau Module 3/7)

## Lưu ý

Không escalate quyền cluster-admin để “cho xong”. Ưu tiên chỉnh sizing và NetworkPolicy đúng nhu cầu lab.
