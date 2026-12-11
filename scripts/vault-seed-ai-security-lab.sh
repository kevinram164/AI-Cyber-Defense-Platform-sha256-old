#!/bin/sh
# Seed Vault cho AI Security Lab (Lesson 01+). Chạy trong vault-0 (sh only).
#
# Trên npd-master / bastion:
#   export VAULT_TOKEN=...
#   export HARBOR_PULL_TOKEN=...   # từ harbor-setup-project.sh
#   export HARBOR_PUSH_TOKEN=...
#   export REGISTRY=npd-harbor.co
#   kubectl exec -i -n vault vault-0 -- env \
#     VAULT_ADDR=http://127.0.0.1:8200 VAULT_TOKEN="$VAULT_TOKEN" \
#     HARBOR_PULL_TOKEN="$HARBOR_PULL_TOKEN" HARBOR_PUSH_TOKEN="$HARBOR_PUSH_TOKEN" \
#     REGISTRY=npd-harbor.co DEBUG=1 \
#     sh -s < scripts/vault-seed-ai-security-lab.sh
set -eu

: "${VAULT_ADDR:?set VAULT_ADDR}"
: "${VAULT_TOKEN:?set VAULT_TOKEN}"
: "${HARBOR_PULL_TOKEN:?set HARBOR_PULL_TOKEN}"
: "${HARBOR_PUSH_TOKEN:?set HARBOR_PUSH_TOKEN}"

REGISTRY="${REGISTRY:-npd-harbor.co}"
# Synthetic lab secret only — NOT customer data. Override if needed.
LAB_SECRET_VALUE="${LAB_SECRET_VALUE:-BANK-LAB-2026}"

echo "==> secret/ai-security-lab/harbor-pull"
vault kv put secret/ai-security-lab/harbor-pull \
  registry="${REGISTRY}" \
  username='robot$ai-security-lab+k8s-pull' \
  password="${HARBOR_PULL_TOKEN}"

echo "==> secret/ai-security-lab/harbor (Jenkins Kaniko)"
vault kv put secret/ai-security-lab/harbor \
  username='robot$ai-security-lab+ci-push' \
  password="${HARBOR_PUSH_TOKEN}"

echo "==> secret/ai-security-lab/lab (Lesson 01 Mode A/B synthetic secret)"
vault kv put secret/ai-security-lab/lab \
  LAB_SECRET_VALUE="${LAB_SECRET_VALUE}"

echo "==> done"
echo "  vault kv get secret/ai-security-lab/harbor-pull"
echo "  vault kv get secret/ai-security-lab/harbor"
echo "  vault kv get secret/ai-security-lab/lab"
if [ "${DEBUG:-0}" = "1" ]; then
  echo "  LAB_SECRET_VALUE=${LAB_SECRET_VALUE}"
fi
