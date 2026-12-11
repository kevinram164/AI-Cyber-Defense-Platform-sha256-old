# Bước 0 — Dedicate npd-worker05 to AI (giống scripts/label-ai-node.sh).
# Chi tiết đầy đủ: deploy/dev-k8s/README.md
#
#   .\scripts\label-ai-node.ps1
#   .\scripts\label-ai-node.ps1 -Node npd-worker05 -DryRun

param(
  [string]$Node = "npd-worker05",
  [switch]$DryRun
)

$ErrorActionPreference = "Stop"

Write-Host "== Context =="
kubectl config current-context

$exists = kubectl get node $Node -o name 2>$null
if (-not $exists) {
  Write-Error "Node $Node not found. Refusing to continue."
}

Write-Host "`n== Plan =="
Write-Host "  label  $Node workertype=ai"
Write-Host "  taint  $Node workload=ai:NoSchedule"

if ($DryRun) {
  Write-Host "`nDryRun only — no changes."
  exit 0
}

kubectl label node $Node workertype=ai --overwrite
kubectl taint nodes $Node workload=ai:NoSchedule --overwrite

Write-Host "`n== Verify =="
kubectl get node $Node --show-labels
kubectl describe node $Node | Select-String -Pattern "Taints:|workertype"
Write-Host "`nNext: Bước 1 Harbor — xem deploy/dev-k8s/README.md"
