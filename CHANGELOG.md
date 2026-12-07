# Changelog

All notable changes to this project are documented in this file.

## [Unreleased] – Lesson 01

### Added

- Cursor rules under `.cursor/rules/` (project, architecture, coding, security, kubernetes, testing, learning).
- Core docs: `README.md`, `ROADMAP.md`, `PROGRESS.md`, `Makefile`, `.gitignore`.
- Ollama serving: Helm chart + plain Kubernetes manifests + model download guide.
- Chat API (`apps/chat-api`): FastAPI, Ollama client, streaming, metrics, lab modes, OTEL hook.
- Chat Web UI (`apps/chat-web`): React/TypeScript lab chat with security modes and telemetry panel.
- Security lab cases + Python test runner producing JSON/Markdown reports.
- Observability baseline docs and Prometheus/OTEL instrumentation hooks.
- Lesson 01 threat model (STRIDE + OWASP LLM mapping).
- Cluster discovery helper script (`scripts/cluster-discovery.ps1`).
- Jenkins integration: root `Jenkinsfile` using `@Library('platform')` / `platformPipeline`.
- GitOps image values: `deploy/lab/values/values-images-chat-api.yaml`, `values-images-chat-web.yaml`.
