# Read-only discovery helpers for Lesson 01 planning/deploy readiness.
# Run on a workstation that has kubectl configured to the lab cluster.

Write-Host "== Context =="
kubectl config current-context
kubectl version --short

Write-Host "`n== Nodes (allocatable) =="
kubectl get nodes -o custom-columns=NAME:.metadata.name,CPU:.status.allocatable.cpu,MEMORY:.status.allocatable.memory,READY:.status.conditions[-1].type

Write-Host "`n== StorageClasses =="
kubectl get storageclass

Write-Host "`n== Ingress / Cilium quick view =="
kubectl get pods -A | Select-String -Pattern "cilium|hubble|ingress|haproxy|harbor|argocd|jenkins|instana"

Write-Host "`n== Existing ai-security-lab? =="
kubectl get ns ai-security-lab -o name 2>$null

Write-Host "`nDone. No changes were made."
