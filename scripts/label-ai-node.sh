#!/usr/bin/env bash
# Dedicate npd-worker05 to AI (label + taint). Idempotent.
#   bash scripts/label-ai-node.sh
#   DRY_RUN=1 bash scripts/label-ai-node.sh
set -euo pipefail

NODE="${AI_NODE:-npd-worker05}"

echo "==> Context: $(kubectl config current-context)"
kubectl get node "${NODE}" >/dev/null

echo "==> Plan: label workertype=ai ; taint workload=ai:NoSchedule on ${NODE}"
if [[ "${DRY_RUN:-0}" == "1" ]]; then
  echo "DryRun only."
  exit 0
fi

kubectl label node "${NODE}" workertype=ai --overwrite
kubectl taint nodes "${NODE}" workload=ai:NoSchedule --overwrite

echo "==> Verify"
kubectl get node "${NODE}" --show-labels | tr ',' '\n' | grep -E 'workertype|hostname' || true
kubectl describe node "${NODE}" | grep -E '^Taints:' -A2 || true
echo "Done."
