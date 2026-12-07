# Lesson 01 – Deployment Guide

> Trạng thái: khung. Chi tiết Helm/manifest sẽ được bổ sung sau Module 2–4.

## Nguyên tắc

1. Xác nhận `kubectl` context đúng cluster lab.
2. Chỉ deploy vào namespace `ai-security-lab`.
3. Không thay đổi workload ngoài phạm vi Lesson 01.
4. Không tạo Ingress public cho Ollama.

## Thứ tự triển khai đề xuất

1. Xác nhận context + StorageClass + allocatable resources (read-only)
2. Deploy Ollama Helm chart (`platform/llm-serving/helm/ollama`)
3. Pull/verify model (`platform/llm-serving/docs/model-download.md`)
4. Chat Backend
5. Chat Web UI
6. Chạy health checks

## Module 2 – Ollama

```bash
kubectl config current-context
helm upgrade --install ollama ./platform/llm-serving/helm/ollama \
  --namespace ai-security-lab \
  --create-namespace
kubectl -n ai-security-lab get pods,svc,pvc,jobs
```

Chi tiết: `platform/llm-serving/README.md`

## CI – Jenkins (tái sử dụng shared library)

Catalog project: `ai-cyber-defense` trong `jenkins-shared-library`.

```text
Jenkinsfile → platformPipeline(project: ai-cyber-defense)
  → Kaniko build chat-api / chat-web
  → push npd-harbor.co/ai-cyber-defense/*
  → bump deploy/lab/values/values-images-*.yaml
```

Chi tiết: `pipelines/jenkins/README.md`

## Rollback / cleanup (sơ bộ)

```bash
# Chỉ chạy khi đã xác nhận đúng context và namespace lab
helm uninstall ollama -n ai-security-lab
kubectl delete pvc -n ai-security-lab -l app.kubernetes.io/name=ollama
# Full lab cleanup (destructive for entire Lesson 01 namespace):
# kubectl delete namespace ai-security-lab
```
