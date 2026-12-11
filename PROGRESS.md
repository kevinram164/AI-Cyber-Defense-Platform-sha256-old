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
| Feature branch / remote | DONE | Repo `AI-Cyber-Defense-Platform`; working on `main` |
| Local python/node/kubectl/helm | DONE | kubectl + helm; python/node present; **docker MISSING** |
| Kubernetes discovery | DONE (2026-12-11) | Context `kubernetes-admin@kubernetes`; SC `nfs-csi`; Harbor `npd-harbor.co` |
| Dedicated AI node | READY (not labeled yet) | `npd-worker05` joined; ~6c/~16Gi; low allocation — awaiting `scripts/label-ai-node.ps1` |
| GitOps manifests | DONE (code) | `deploy/dev-k8s/argocd/*` (AppProject + app-of-apps + ollama/chat apps) |
| Ollama sizing | DONE | Dedicated node: request 3CPU/6Gi, limit 5CPU/12Gi; `workertype=ai` + taint toleration |
| Ollama deployed | NOT TESTED | Await: label node → push Git → apply ArgoCD root |
| Model download | NOT TESTED | Target `qwen2.5:3b` |
| Chat API runtime | NOT TESTED | Needs Harbor images + manual Argo sync |
| Chat UI runtime | NOT TESTED | Needs Harbor images + manual Argo sync |
| Security tests executed | NOT TESTED | Report marked NOT TESTED |

## Decisions logged

- Lesson 01 only; no Phase 2 components.
- Default model: `qwen2.5:3b` (fallback `qwen2.5:1.5b` / `llama3.2:3b`).
- Synthetic secret `BANK-LAB-2026` for lab only.
- **Dedicated node:** `npd-worker05` with `workertype=ai` + taint `workload=ai:NoSchedule`.
- **Deploy model:** GitOps (ArgoCD app-of-apps) giống npd-shop/fineract — không helm tay cho môi trường chính.
- Chat apps: manual sync until Harbor images exist; Ollama: automated sync.

## Next actions for user

Làm **đúng thứ tự** trong `deploy/dev-k8s/README.md`:

0. `scripts/label-ai-node.sh` (npd-worker05)
1. `scripts/harbor-setup-project.sh` → lấy PULL/PUSH token
2. Pipe `vault-seed-ai-security-lab.sh` vào vault-0
3. `vault-setup-k8s-auth.sh` (cloud-native-platform, đã thêm ai-security-lab) + `create-harbor-pull-secret.sh`
4. Commit/push AI repo + **jenkins-shared-library** (`ai-cyber-defense` catalog) + vault-setup trên cloud-native-platform
5. `scripts/bootstrap-dev-k8s.sh` → verify Ollama trên worker05
6. Tạo Jenkins Multibranch → `BUILD_TARGET=all` → Harbor + bump values-images
7. Verify chat pods + security runner
