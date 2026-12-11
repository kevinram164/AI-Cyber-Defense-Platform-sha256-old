#!/usr/bin/env bash
# Orchestrator — KHÔNG thay Bước 0–3. Chỉ kiểm tra preflight + apply Argo (Bước 5).
# Chạy sau: label AI node, Harbor robots, Vault seed, harbor-pull-creds, git push.
#
#   export VAULT_TOKEN=...
#   bash scripts/bootstrap-dev-k8s.sh
set -euo pipefail

NS=ai-security-lab
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
VAULT_NS="${VAULT_NS:-vault}"
NODE="${AI_NODE:-npd-worker05}"

echo "==> Context"
kubectl config current-context

echo "==> Preflight (Bước 0–3 + Git phải xong trước Argo)"
missing=0

if ! kubectl get node "${NODE}" >/dev/null 2>&1; then
  echo "MISSING: node ${NODE}"
  missing=1
else
  wt="$(kubectl get node "${NODE}" -o jsonpath='{.metadata.labels.workertype}' 2>/dev/null || true)"
  if [[ "${wt}" != "ai" ]]; then
    echo "MISSING: label workertype=ai on ${NODE}  → scripts/label-ai-node.ps1 (hoặc .sh)"
    missing=1
  else
    echo "OK      ${NODE} workertype=ai"
  fi
  taints="$(kubectl get node "${NODE}" -o jsonpath='{.spec.taints}' 2>/dev/null || true)"
  if [[ "${taints}" != *"workload"* ]] || [[ "${taints}" != *"ai"* ]]; then
    echo "WARN: taint workload=ai:NoSchedule có thể chưa có trên ${NODE} — kiểm tra describe node"
  fi
fi

if ! kubectl -n "${NS}" get secret harbor-pull-creds >/dev/null 2>&1; then
  echo "MISSING: ${NS}/harbor-pull-creds  → Bước 3 create-harbor-pull-secret.sh"
  missing=1
else
  echo "OK      ${NS}/harbor-pull-creds"
fi

if [[ -n "${VAULT_TOKEN:-}" ]]; then
  if ! kubectl exec -n "${VAULT_NS}" vault-0 -- env VAULT_ADDR=http://127.0.0.1:8200 VAULT_TOKEN="${VAULT_TOKEN}" \
      vault kv get secret/ai-security-lab/harbor-pull >/dev/null 2>&1; then
    echo "MISSING: secret/ai-security-lab/harbor-pull  → Bước 2 vault-seed"
    missing=1
  else
    echo "OK      secret/ai-security-lab/harbor-pull"
  fi
else
  echo "NOTE: chưa set VAULT_TOKEN — bỏ qua check Vault KV"
fi

if [[ "${missing}" -eq 1 && "${FORCE:-0}" != "1" ]]; then
  echo
  echo "Dừng. Hoàn tất Bước 0–3 (xem deploy/dev-k8s/README.md) rồi chạy lại,"
  echo "hoặc FORCE=1 $0 (lab only — không khuyến nghị)."
  exit 1
fi

echo "==> Argo AppProject + root app (Bước 5)"
kubectl apply -f "$ROOT/deploy/dev-k8s/argocd/appproject.yaml"
kubectl apply -f "$ROOT/deploy/dev-k8s/argocd/app-of-apps.yaml"

echo
echo "Done. Theo dõi:"
echo "  kubectl -n argocd get app | grep ai-"
echo "  kubectl -n ${NS} get pods,svc,pvc,jobs -o wide -w"
echo "  # Ollama phải schedule trên ${NODE}"
