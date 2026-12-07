# Jenkins CI – AI Cyber Defense (Lesson 01)

Tận dụng **jenkins-shared-library** (`@Library('platform')`), không viết pipeline riêng.

## Flow

```text
Push AI-Cyber-Defense-Platform
  → Jenkins (Kaniko)
  → Harbor npd-harbor.co/ai-cyber-defense/<service>:<git-sha>
  → bump deploy/lab/values/values-images-*.yaml
  → ArgoCD sync (khi Application lab đã tạo)
```

| Service | Context | Image | GitOps values |
|---------|---------|-------|---------------|
| `chat-api` | `apps/chat-api` | `…/ai-cyber-defense/chat-api` | `deploy/lab/values/values-images-chat-api.yaml` |
| `chat-web` | `apps/chat-web` | `…/ai-cyber-defense/chat-web` | `deploy/lab/values/values-images-chat-web.yaml` |

Ollama **không** build qua Jenkins (image upstream `ollama/ollama`).

## Preconditions

1. Push catalog `ai-cyber-defense` trong repo `jenkins-shared-library` lên `main`.
2. Harbor project `ai-cyber-defense` tồn tại; robot push được (Vault `platform/harbor`).
3. Jenkins job Multibranch/Pipeline trỏ repo này, Jenkinsfile ở root.
4. Lần đầu chọn `BUILD_TARGET=all` hoặc `chat-api` (tránh `auto` khi chưa có diff).

## Deploy sau khi image có tag

```bash
helm upgrade --install chat-api ./deploy/helm/chat-api \
  -n ai-security-lab --create-namespace \
  -f ./deploy/helm/chat-api/values.yaml \
  -f ./deploy/lab/values/values-images-chat-api.yaml

helm upgrade --install chat-web ./deploy/helm/chat-web \
  -n ai-security-lab \
  -f ./deploy/helm/chat-web/values.yaml \
  -f ./deploy/lab/values/values-images-chat-web.yaml
```

## Không làm ở Lesson 01

- Không gắn Keycloak/Vault vào chat app.
- Không đổi workload ngoài `ai-security-lab`.
