# Progress Tracker

Cập nhật theo tiến độ thực tế. Không ghi kết quả kiểm thử giả.

**Branch:** `feature/phase-01-lesson-01-llm-fundamentals`  
**Phase:** 1 – AI Engineering Fundamentals  
**Lesson:** 01 – LLM Architecture, Model Serving & Inference Fundamentals  
**Last updated:** 2026-12-07

## Module status

| # | Module | Status | Notes |
|---|--------|--------|-------|
| 1 | Cursor Rules & Project Documentation | DONE | Rules + README/ROADMAP/PROGRESS/CHANGELOG + docs scaffolding |
| 2 | Ollama Model Serving | DONE (code) / Deploy NOT TESTED | Helm + plain manifests; no cluster apply |
| 3 | FastAPI Chat Backend | DONE (code) / Runtime NOT TESTED | Endpoints, metrics, lab modes, unit tests authored |
| 4 | Chat Web UI | DONE (code) / Runtime NOT TESTED | React/Vite enterprise lab UI |
| 5 | Security Lab (Vulnerable + Secure) | DONE (code) / Exec NOT TESTED | Mode A/B in API + UI + YAML cases |
| 6 | Security Test Runner | DONE (code) / Exec NOT TESTED | `security/security-tests/lesson-01/runner.py` |
| 7 | Observability | DONE (baseline code/docs) / Live NOT TESTED | JSON logs, Prometheus `/metrics`, optional OTEL |
| 8 | Threat Model & Security Assessment | DONE (threat model) / Assessment NOT TESTED | Threat model complete; assessment awaits live runner |

## Environment checks

| Item | Status | Evidence |
|------|--------|----------|
| Feature branch | DONE | `feature/phase-01-lesson-01-llm-fundamentals` |
| Local python/node/kubectl/helm | MISSING | Not in PATH on agent Windows session |
| Kubernetes discovery | NOT TESTED | Use `scripts/cluster-discovery.ps1` on admin host |
| Ollama deployed | NOT TESTED | |
| Model download | NOT TESTED | |
| Chat API runtime | NOT TESTED | |
| Chat UI runtime | NOT TESTED | |
| Security tests executed | NOT TESTED | Report marked NOT TESTED |

## Decisions logged

- Lesson 01 only; no Phase 2 components.
- Dual Ollama delivery: Helm chart + plain manifests.
- Default model: `granite3.3:2b` (verify before pull).
- Synthetic secret `BANK-LAB-2026` for lab only.
- No cluster mutations from this session.
- CI tái sử dụng `jenkins-shared-library` / `platformPipeline` (project `ai-cyber-defense`); không viết pipeline riêng.
- Harbor: `npd-harbor.co/ai-cyber-defense`; Vault Harbor path tái sử dụng `platform/harbor`.

## Next actions for user

1. Push thay đổi `jenkins-shared-library` (catalog `ai-cyber-defense`) lên `main`.
2. Tạo Harbor project `ai-cyber-defense` (robot push dùng Vault `platform/harbor`).
3. Tạo Jenkins job trỏ `AI-Cyber-Defense-Platform`, chạy `BUILD_TARGET=all`.
4. Discovery read-only + deploy Ollama → API/UI từ image Harbor.
5. Chạy security runner (`--iterations 3`) và review `reports/`.
