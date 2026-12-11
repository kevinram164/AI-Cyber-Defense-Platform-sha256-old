# Changelog

All notable changes to this project are documented in this file.

## [Unreleased] – Lesson 01

### Changed

- Default Lesson 01 model: `granite3.3:2b` → `qwen2.5:3b` (CPU-friendly, free, better Vietnamese for lab).
- Lesson 01 deploy path: Helm tay → **GitOps ArgoCD** (`deploy/dev-k8s`), dedicated node `npd-worker05`.

### Added

- `deploy/dev-k8s/` AppProject, app-of-apps, Applications (ollama auto; chat manual).
- Deploy scripts giống fineract/shop: `harbor-setup-project.sh`, `vault-seed-ai-security-lab.sh`, `bootstrap-dev-k8s.sh`, `label-ai-node.sh|.ps1`.
- README `deploy/dev-k8s/README.md` — Harbor → Vault → pull-secret → GitOps → **Jenkins**.
- `Jenkinsfile` + catalog `ai-cyber-defense` trong `jenkins-shared-library` (`Projects.groovy`).
- `cloud-native-platform` `vault-setup-k8s-auth.sh`: policy/role `ai-security-lab` (+ jenkins-kaniko paths).


- Cursor rules under `.cursor/rules/` (project, architecture, coding, security, kubernetes, testing, learning).
- Core docs: `README.md`, `ROADMAP.md`, `PROGRESS.md`, `Makefile`, `.gitignore`.
- Ollama serving: Helm chart + plain Kubernetes manifests + model download guide.
- Chat API (`apps/chat-api`): FastAPI, Ollama client, streaming, metrics, lab modes, OTEL hook.
- Chat Web UI (`apps/chat-web`): React/TypeScript lab chat with security modes and telemetry panel.
- Security lab cases + Python test runner producing JSON/Markdown reports.
- Observability baseline docs and Prometheus/OTEL instrumentation hooks.
- Lesson 01 threat model (STRIDE + OWASP LLM mapping).
- Cluster discovery helper script (`scripts/cluster-discovery.ps1`).
