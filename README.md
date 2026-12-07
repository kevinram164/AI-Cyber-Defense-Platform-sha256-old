# Enterprise AI Cyber Defense Platform

Nền tảng học tập và thực hành dài hạn để xây dựng năng lực **Enterprise AI Security Architecture**, từ AI Engineering Fundamentals đến AI-powered Cyber Defense.

> Repository làm việc: `enterprise-ai-cyber-defense` (thư mục hiện tại: `AI-Cyber-Defense-Platform`).

## Mục tiêu

- Hiểu bản chất ứng dụng LLM/AI Agent trước khi bảo vệ chúng.
- Xây dựng phòng thủ, phát hiện, điều tra và xử lý sự cố cho AI + IT truyền thống.
- Triển khai Kubernetes-native, self-hosted, tối ưu tài nguyên homelab (CPU inference).
- Dùng làm lab học tập, detection engineering, và demo architecture cho enterprise.

## Phạm vi hiện tại

**Phase 1 / Lesson 01 – LLM Architecture, Model Serving & Inference Fundamentals**

```text
User → Chat Web UI → FastAPI Chat Backend → Ollama → IBM Granite → PVC
```

Namespace lab: `ai-security-lab`

Chưa triển khai Phase 2+: Keycloak, Vault, RAG, MCP, LiteLLM, SIEM, SOAR, v.v.

## Phương pháp học

`Understand → Build → Test → Defend → Detect → Respond → Evaluate`

Mỗi module phải có giải thích kiến trúc, data flow, attack surface, security controls và kiến thức cần nắm.

## Cấu trúc repository (định hướng)

Xem chi tiết trong `ENTERPRISE_AI_CYBER_DEFENSE_PLATFORM.md`. Chỉ tạo source/manifest cho module đang triển khai.

## Theo dõi tiến độ

- Roadmap: [`ROADMAP.md`](ROADMAP.md)
- Tiến độ thực tế: [`PROGRESS.md`](PROGRESS.md)
- Changelog: [`CHANGELOG.md`](CHANGELOG.md)

## Nguyên tắc bảo mật

- Chỉ test trên lab được phép, dùng dữ liệu giả lập.
- Không hardcode secret; không expose LLM ra Internet.
- System Prompt **không** phải authorization boundary.
- Không thay đổi workload ngoài phạm vi lab đã thống nhất.
- Không commit/push/deploy tự động nếu chưa được phê duyệt.

## Bắt đầu nhanh (Lesson 01)

1. Đọc `docs/learning/lesson-01-llm-fundamentals.md`
2. Xem kiến trúc `docs/architecture/lesson-01-architecture.md`
3. Deploy theo `docs/deployment/lesson-01-deployment.md` sau khi xác nhận cluster context
4. Chạy lab `labs/01-llm-fundamentals/`

## Ngôn ngữ

- Tài liệu học / giải thích: **Tiếng Việt**
- Source code, API, biến, comment kỹ thuật, đường dẫn repo: **English**
