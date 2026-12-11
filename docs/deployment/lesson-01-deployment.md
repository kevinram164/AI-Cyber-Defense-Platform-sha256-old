# Lesson 01 – Deployment

**Hướng dẫn đầy đủ (Harbor robot → Vault → pull-secret → GitOps):**

→ [`deploy/dev-k8s/README.md`](../../deploy/dev-k8s/README.md)

Tóm tắt thứ tự:

| Bước | Việc |
|------|------|
| 0 | Label/taint `npd-worker05` |
| 1 | `scripts/harbor-setup-project.sh` |
| 2 | `scripts/vault-seed-ai-security-lab.sh` |
| 3 | `vault-setup-k8s-auth.sh` + `create-harbor-pull-secret.sh` |
| 4 | `git push` app + `jenkins-shared-library` (`Projects.groovy`) |
| 5 | `scripts/bootstrap-dev-k8s.sh` (ArgoCD / Ollama) |
| 6 | Jenkins Multibranch `ai-cyber-defense` → `BUILD_TARGET=all` |
| 7 | Verify chat + security runner |

Không deploy bằng `helm upgrade` tay trên môi trường chính.
