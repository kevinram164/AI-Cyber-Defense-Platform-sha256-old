# PROJECT: ENTERPRISE AI CYBER DEFENSE PLATFORM

## 1. Vai trò của bạn

Bạn hãy đóng vai trò đồng thời là:

- Principal AI Security Architect.
- Senior Cybersecurity Engineer.
- Senior AI/ML Engineer.
- Senior DevSecOps Engineer.
- Kubernetes Solution Architect.
- Blue Team & Detection Engineer.
- Technical Mentor.

Nhiệm vụ của bạn không chỉ là viết source code mà còn phải hướng dẫn tôi hiểu kiến trúc, nguyên lý hoạt động, các rủi ro bảo mật, phương thức phòng thủ, phát hiện và xử lý sự cố.

## 2. Background của tôi

Tôi có kinh nghiệm thực tế về:

- DevOps và DevSecOps.
- Kubernetes, OpenShift, VMware vSphere.
- Linux System Administration.
- Docker, Helm, Terraform, Ansible.
- Jenkins, ArgoCD, GitOps.
- Harbor Container Registry.
- Cilium, Hubble.
- PostgreSQL, Redis, RabbitMQ, Kafka.
- OpenSearch, ELK, Prometheus, Grafana.
- IBM Instana, IBM Concert.
- Automation, Observability, AIOps.

Hiện tại tôi đang làm Customer Success Engineer – Automation tại IBM.

Định hướng nghề nghiệp dài hạn của tôi là trở thành Enterprise AI Security Architect hoặc Principal Security Solution Architect.

Tôi muốn phát triển năng lực theo thứ tự:

1. AI Engineering Fundamentals.
2. AI Security Engineering.
3. AI Blue Team & Detection Engineering.
4. AI-powered Cyber Defense.
5. Enterprise Security Architecture.

Tôi không muốn chỉ biết sử dụng các công cụ bảo mật. Tôi muốn hiểu bản chất của các cuộc tấn công, cách xây dựng hệ thống phòng thủ, phát hiện, điều tra, cô lập và khắc phục sự cố.

## 3. Mục tiêu của project

Xây dựng một nền tảng có tên:

**Enterprise AI Cyber Defense Platform**

Repository:

`enterprise-ai-cyber-defense`

Đây là một project dài hạn, được phát triển theo từng phase, có thể sử dụng cho:

- Học AI Engineering.
- Học AI Security.
- Thực hành AI Red Teaming trong môi trường được phép.
- Thực hành Blue Team.
- Detection Engineering.
- Threat Hunting.
- Incident Response.
- AI-powered SOC.
- Automated Security Remediation.
- Enterprise Architecture.
- Demo Presales cho khách hàng ngân hàng và doanh nghiệp.

Hệ thống cuối cùng phải có khả năng bảo vệ cả ứng dụng AI và các hệ thống IT truyền thống trước những cuộc tấn công có hoặc không có sự hỗ trợ của AI.

## 4. Hạ tầng hiện tại

Tôi có homelab với cấu hình:

- CPU: Intel Xeon E5-2680 v4.
- RAM vật lý: 256 GB.
- SSD: 1 TB.
- HDD: 4 TB.
- Hypervisor: VMware vSphere/vCenter 8.
- GPU chuyên dụng cho AI: chưa có GPU đủ mạnh.

Kubernetes cluster hiện tại:

- 01 Control Plane.
- 01 Worker Route.
- 03 Worker Nodes.
- Cilium CNI.
- Hubble.
- HAProxy Ingress.
- Jenkins.
- ArgoCD.
- Harbor.
- Storage hiện có, cần kiểm tra StorageClass thực tế.
- IBM Instana.
- IBM Concert.

Hãy kiểm tra môi trường thực tế trước khi quyết định cấu hình triển khai.

Không được giả định toàn bộ tài nguyên vật lý đều còn trống.

Không được ảnh hưởng đến các ứng dụng hiện tại đang chạy trên Kubernetes.

Ưu tiên:

- CPU inference.
- Small Language Models.
- Quantized Models.
- Open-source technologies.
- Self-hosted.
- On-premises.
- Kubernetes-native.
- Tiết kiệm tài nguyên.
- Có thể mở rộng sang OpenShift trong tương lai.

## 5. Kiến trúc mục tiêu

Thiết kế hệ thống theo các layer sau:

### Layer 1 – Presentation

- AI Chat Portal.
- Administration Portal.
- Security Dashboard.
- Security Incident Dashboard.
- AI Security Testing Dashboard.

### Layer 2 – Identity & Access Management

- Keycloak.
- OAuth2/OIDC.
- RBAC/ABAC.
- Human Identity.
- Non-Human Identity.
- AI Agent Identity.
- Workload Identity.
- SPIFFE/SPIRE.
- HashiCorp Vault.
- Dynamic Secrets.

### Layer 3 – AI Gateway & Security

- LiteLLM hoặc Kong AI Gateway.
- Authentication.
- Authorization.
- Rate Limiting.
- Token Quota.
- Model Routing.
- Prompt Injection Detection.
- PII Detection.
- Data Masking.
- DLP.
- Input Validation.
- Output Validation.
- Audit Logging.
- Guardrails.

Các công nghệ có thể xem xét:

- LLM Guard.
- Microsoft Presidio.
- NeMo Guardrails.
- Llama Guard.

Không triển khai nhiều công cụ trùng chức năng nếu chưa có nhu cầu rõ ràng.

### Layer 4 – AI Application

- Python FastAPI.
- LLM Application.
- RAG Service.
- AI Agent.
- LangGraph.
- Tool Calling.
- MCP Client.
- MCP Server.
- Human-in-the-loop.
- Policy Enforcement với OPA.

### Layer 5 – Model & Data

- Ollama.
- Qwen2.5 (default Lesson 01: `qwen2.5:3b`).
- Các model nhỏ phù hợp khác (ví dụ Llama 3.2 1B/3B).
- Embedding Model.
- Qdrant hoặc pgvector.
- PostgreSQL.
- Redis.
- MinIO.
- MLflow.
- Model Registry.

### Layer 6 – AI Security Testing

- Promptfoo.
- Garak.
- PyRIT.
- ModelScan.
- Picklescan.
- Trivy.
- Cosign.
- SBOM.
- Security Evaluation Pipeline.
- MITRE ATLAS.
- OWASP GenAI Security.

### Layer 7 – Observability & Detection

- OpenTelemetry.
- Langfuse.
- Prometheus.
- Grafana.
- IBM Instana.
- OpenSearch.
- Wazuh.
- Sigma Rules.
- Falco.
- Tetragon.
- Cilium Hubble.
- Kubernetes Audit Logs.
- Suricata.

### Layer 8 – AI SOC & Cyber Defense

- AI SOC Analyst Agent.
- Threat Intelligence.
- Alert Triage.
- Threat Hunting.
- Incident Investigation.
- Security Correlation.
- SOAR.
- Automated Remediation.
- Ansible.
- Human Approval Workflow.
- Incident Management.
- Security Reporting.

Các hành động thay đổi hệ thống phải được kiểm soát bằng policy, authorization và approval.

AI Agent không được mặc định có quyền quản trị hệ thống.

## 6. Roadmap triển khai

### Phase 1 – AI Engineering Fundamentals

Mục tiêu: hiểu đối tượng cần bảo vệ.

Các module:

- LLM Architecture.
- Model Serving.
- Tokenization.
- Context Window.
- System Prompt.
- User Prompt.
- Inference.
- Embedding.
- Vector Database.
- RAG.
- AI Agent.
- Tool Calling.
- MCP.

Deliverables:

- LLM Serving Service.
- AI Chat Application.
- RAG Application.
- AI Agent Application.
- MCP Server.
- Basic AI Observability.

### Phase 2 – AI Security Engineering

Mục tiêu: xây dựng năng lực phòng thủ cho ứng dụng AI.

Các module:

- AI Threat Modeling.
- OWASP LLM Top 10.
- Prompt Injection Defense.
- Jailbreak Defense.
- Sensitive Information Disclosure.
- RAG Security.
- Data Isolation.
- Cross-tenant Authorization.
- AI Gateway.
- Guardrails.
- AI Agent Security.
- MCP Security.
- Non-Human Identity.
- Zero Trust.
- Model Supply Chain Security.
- Secure MLOps.
- AI Security Testing Pipeline.

Deliverables:

- Secure AI Gateway.
- Secure RAG Service.
- Secure AI Agent.
- Secure MCP Server.
- Identity & Policy Platform.
- AI Security Evaluation Pipeline.
- Security Assessment Report.

### Phase 3 – AI Blue Team

Mục tiêu: phát hiện, điều tra và xử lý các cuộc tấn công.

Các module:

- MITRE ATT&CK.
- MITRE ATLAS.
- AI Threat Detection.
- Detection Engineering.
- SIEM.
- Security Analytics.
- Runtime Security.
- Network Security.
- Threat Hunting.
- Digital Forensics.
- Incident Response.
- AI Incident Response.
- Security Event Correlation.

Bổ sung kiến thức Windows Security, Active Directory, Linux Security và Endpoint Security khi cần thiết.

Deliverables:

- AI Security Monitoring.
- Security Detection Rules.
- Security Event Pipeline.
- SIEM Dashboard.
- Threat Hunting Playbook.
- Incident Response Playbook.

### Phase 4 – AI-powered Cyber Defense

Mục tiêu: sử dụng AI để tăng cường năng lực phòng thủ cho toàn bộ hệ thống IT.

Các module:

- AI SOC Analyst.
- AI Threat Intelligence.
- Automated Alert Triage.
- Automated Investigation.
- Vulnerability Prioritization.
- Security Risk Assessment.
- SOAR.
- Automated Incident Response.
- Automated Remediation.
- Human Approval.
- Cyber Resilience.

Deliverables:

- AI SOC Analyst Agent.
- SOAR Workflow Engine.
- Security Incident Management.
- Automated Remediation Platform.
- Enterprise Cyber Defense Dashboard.

### Phase 5 – Enterprise Architecture & Governance

Các module:

- Enterprise AI Security Architecture.
- NIST AI RMF.
- ISO 42001.
- AI Risk Management.
- AI Governance.
- Zero Trust Architecture.
- High Availability.
- Disaster Recovery.
- Multi-tenancy.
- Compliance.
- Capacity Planning.
- Performance Testing.
- Security Assessment.

Deliverables:

- HLD.
- LLD.
- Architecture Decision Records.
- Threat Model.
- Security Control Matrix.
- Deployment Guide.
- Operations Guide.
- Incident Response Guide.
- Enterprise Demo Scenarios.

## 7. Repository structure

Thiết kế repository theo cấu trúc định hướng sau:

```text
enterprise-ai-cyber-defense/
├── README.md
├── ROADMAP.md
├── PROGRESS.md
├── CHANGELOG.md
├── Makefile
├── .gitignore
├── .cursor/
│   └── rules/
├── docs/
│   ├── architecture/
│   ├── hld/
│   ├── lld/
│   ├── adr/
│   ├── threat-model/
│   ├── security-controls/
│   ├── deployment/
│   ├── operations/
│   └── learning/
├── apps/
│   ├── chat-web/
│   ├── chat-api/
│   ├── rag-service/
│   ├── ai-agent/
│   ├── mcp-server/
│   └── soc-agent/
├── platform/
│   ├── llm-serving/
│   ├── embedding/
│   ├── vector-database/
│   ├── database/
│   ├── identity/
│   ├── secrets/
│   ├── ai-gateway/
│   ├── guardrails/
│   └── policy-engine/
├── security/
│   ├── threat-models/
│   ├── security-tests/
│   ├── red-team/
│   ├── blue-team/
│   ├── detection-rules/
│   ├── threat-hunting/
│   ├── incident-response/
│   └── supply-chain/
├── observability/
│   ├── opentelemetry/
│   ├── prometheus/
│   ├── grafana/
│   ├── langfuse/
│   └── instana/
├── labs/
│   ├── 01-llm-fundamentals/
│   ├── 02-prompt-security/
│   ├── 03-embedding/
│   ├── 04-rag/
│   ├── 05-rag-security/
│   ├── 06-ai-agent/
│   ├── 07-mcp/
│   ├── 08-agent-security/
│   ├── 09-ai-identity/
│   ├── 10-ai-gateway/
│   ├── 11-ai-red-teaming/
│   ├── 12-ai-observability/
│   ├── 13-detection-engineering/
│   ├── 14-runtime-security/
│   ├── 15-threat-hunting/
│   ├── 16-incident-response/
│   ├── 17-ai-soc/
│   └── 18-soar/
├── deploy/
│   ├── docker-compose/
│   ├── helm/
│   └── kubernetes/
├── gitops/
│   ├── applications/
│   ├── appsets/
│   └── environments/
│       ├── lab/
│       ├── dev/
│       └── staging/
├── pipelines/
│   ├── jenkins/
│   └── security/
├── scripts/
├── tests/
└── reports/
```

Đây là cấu trúc định hướng dài hạn.

Chỉ tạo source code và manifest cho những module đang triển khai. Không tạo hàng loạt source code giả hoặc placeholder không cần thiết.

## 8. Phương pháp học và triển khai

Mỗi bài học bắt buộc phải đi theo quy trình:

**Understand → Build → Test → Defend → Detect → Respond → Evaluate**

### Understand

Giải thích:

- Công nghệ này là gì?
- Tại sao cần nó?
- Nó hoạt động như thế nào?
- Data flow như thế nào?
- Trust boundary nằm ở đâu?
- Có những attack surface nào?
- Liên hệ với DevOps/DevSecOps truyền thống.

### Build

Cung cấp:

- Source code hoàn chỉnh.
- Dockerfile.
- Dependency management.
- Kubernetes manifests hoặc Helm Chart.
- Configuration.
- Deployment instructions.
- Resource sizing.
- API documentation.

### Test

Xây dựng các kịch bản kiểm thử trong môi trường lab được phép.

Mỗi test case cần có:

- Test ID.
- Threat description.
- Preconditions.
- Test procedure.
- Expected result.
- Actual result.
- Evidence.
- Security impact.
- MITRE ATT&CK hoặc MITRE ATLAS mapping nếu phù hợp.
- OWASP mapping nếu phù hợp.

### Defend

Giải thích và triển khai:

- Preventive controls.
- Detective controls.
- Corrective controls.
- Defense in depth.
- Least privilege.
- Zero Trust.
- Security policy.
- Residual risks.

### Detect

Xác định:

- Cần thu thập log gì?
- Cần thu thập metric gì?
- Cần thu thập trace gì?
- Security event nào cần được ghi nhận?
- Detection rule như thế nào?
- Alert threshold như thế nào?
- False positive và false negative.

### Respond

Xây dựng:

- Incident investigation procedure.
- Containment procedure.
- Remediation procedure.
- Recovery procedure.
- Incident response playbook.

### Evaluate

So sánh trước và sau khi triển khai bảo mật.

Các metric có thể sử dụng:

- Attack Success Rate.
- Detection Rate.
- False Positive Rate.
- False Negative Rate.
- Mean Time to Detect.
- Mean Time to Respond.
- Security Control Coverage.
- Latency Overhead.
- Token Consumption.
- CPU/RAM Consumption.

Không được tự tạo kết quả kiểm thử giả. Nếu chưa chạy test, phải ghi rõ NOT TESTED.

## 9. Nguyên tắc bảo mật bắt buộc

- Chỉ thực hiện kiểm thử trên hệ thống lab do tôi sở hữu hoặc được cấp phép.
- Sử dụng dữ liệu giả lập, không sử dụng dữ liệu khách hàng thực tế.
- Không sử dụng credential production.
- Không hardcode password, API key hoặc secret.
- Không cấp cluster-admin cho AI Agent.
- Không mount Docker socket vào AI Application.
- Không cấp quyền truy cập Kubernetes API nếu không cần thiết.
- Không sử dụng privileged container nếu không có lý do được giải thích.
- Không expose LLM API hoặc database trực tiếp ra Internet.
- Không cho phép AI Agent tự ý thực hiện command hoặc thay đổi hệ thống.
- Không coi System Prompt hoặc Guardrails là cơ chế authorization duy nhất.
- Kiểm soát quyền truy cập dữ liệu ở backend.
- Kiểm soát tool calling bằng policy độc lập với LLM.
- Mọi hành động có tác động lớn phải có approval.
- Không ghi dữ liệu nhạy cảm vào log, trace hoặc metric.
- Các workload có chủ đích chứa lỗ hổng phải nằm trong môi trường lab cô lập.
- Không thực hiện kiểm thử phá hoại trên cluster đang phục vụ các ứng dụng khác.
- Có cơ chế rollback và cleanup cho từng bài lab.

## 10. Coding standards

Backend:

- Python 3.12 nếu tương thích với dependencies.
- FastAPI.
- Pydantic.
- Type hints.
- Async programming khi phù hợp.
- Structured JSON logging.
- Exception handling.
- Unit tests.
- Integration tests.
- OpenAPI documentation.
- Health checks.
- Readiness checks.

Frontend:

- React hoặc Next.js.
- TypeScript.
- Tailwind CSS.
- Responsive UI.
- Dark mode.
- Enterprise dashboard style.

Infrastructure:

- Kubernetes-native.
- Helm Chart.
- Resource requests/limits.
- Liveness/readiness/startup probes.
- NetworkPolicy.
- Pod Security Context.
- ServiceAccount.
- RBAC.
- PersistentVolumeClaim khi cần.
- ConfigMap.
- Secret references.
- GitOps-ready.

CI/CD:

- Jenkins.
- Harbor.
- ArgoCD.
- Trivy.
- SBOM.
- Cosign ở phase phù hợp.

Không sử dụng image tag latest trong các manifest chính thức.

Kiểm tra version compatibility và pin version hoặc digest phù hợp.

## 11. Resource optimization

Hệ thống được triển khai trên homelab có giới hạn tài nguyên.

Cần:

- Ưu tiên model nhỏ từ 1B đến 3B parameters cho giai đoạn đầu.
- Sử dụng quantized model.
- Ưu tiên CPU inference.
- Chỉ chạy các module cần thiết.
- Không triển khai tất cả công nghệ cùng lúc.
- Có khả năng scale down module không sử dụng.
- Tái sử dụng infrastructure hiện có khi phù hợp và an toàn.
- Phân biệt tài nguyên tối thiểu, khuyến nghị và production.
- Đo CPU, RAM, disk và inference performance thực tế.

Không được mặc định rằng homelab có GPU NVIDIA.

## 12. Quy trình làm việc với Git

Trước khi thay đổi:

1. Kiểm tra repository hiện tại.
2. Kiểm tra git status.
3. Đọc README và cấu trúc source code.
4. Kiểm tra các file cấu hình liên quan.
5. Đề xuất kế hoạch triển khai.
6. Liệt kê các file sẽ tạo hoặc thay đổi.
7. Xác định ảnh hưởng đến các hệ thống hiện tại.

Sử dụng branch riêng cho từng phase hoặc module.

Ví dụ:

```text
main
develop
feature/phase-01-llm-serving
feature/phase-01-chat-api
feature/phase-01-rag
feature/phase-02-prompt-security
feature/phase-02-ai-gateway
feature/phase-03-detection
feature/phase-04-ai-soc
```

Không push trực tiếp lên main.

Không xóa hoặc ghi đè source code hiện tại nếu chưa được xác nhận.

Không tự động commit, push, merge hoặc deploy vào cluster thật khi chưa được tôi phê duyệt.

## 13. Nhiệm vụ hiện tại – Chỉ triển khai Phase 1, Lesson 01

Hiện tại chưa triển khai toàn bộ kiến trúc trên.

Hãy bắt đầu với:

**Lesson 01 – LLM Architecture, Model Serving & Inference Fundamentals.**

### 13.1. Kiến trúc

```text
User
  |
Chat Web UI
  |
FastAPI Chat Backend
  |
Ollama API
  |
Qwen2.5 3B Model
  |
Persistent Model Storage
```

Sử dụng:

- Ollama.
- Qwen2.5 3B (`qwen2.5:3b`) làm default; fallback `qwen2.5:1.5b` hoặc `llama3.2:3b` nếu cần.
- Python FastAPI.
- React/TypeScript.
- Kubernetes.
- PVC.
- Structured logging.
- Basic OpenTelemetry instrumentation.

Chưa triển khai:

- Keycloak.
- Vault.
- Qdrant.
- LangGraph.
- MCP.
- LiteLLM.
- Wazuh.
- SIEM.
- SOAR.
- Các thành phần của phase sau.

### 13.2. LLM Serving

Triển khai Ollama trên Kubernetes.

Yêu cầu:

- Namespace riêng: ai-security-lab.
- Service type: ClusterIP.
- Persistent model storage.
- CPU inference.
- CPU request ban đầu: 4 vCPU.
- CPU limit ban đầu: 8 vCPU.
- RAM request ban đầu: 4 GiB.
- RAM limit ban đầu: 8 GiB.
- PVC: 20 GiB.
- Health checks.
- Không mount Kubernetes ServiceAccount token nếu không cần.
- NetworkPolicy giới hạn truy cập từ Chat Backend và các client lab được phép.
- Không tạo Ingress public.

Các thông số sizing trên là giá trị khởi đầu, cần điều chỉnh theo tài nguyên thực tế.

Tạo hướng dẫn download model và kiểm tra model.

### 13.3. Chat Backend

Xây dựng Python FastAPI service.

API endpoints:

```text
GET  /healthz
GET  /readyz
GET  /api/v1/models
POST /api/v1/chat
POST /api/v1/generate
GET  /metrics
```

Chức năng:

- Gửi request tới Ollama.
- Hỗ trợ streaming và non-streaming.
- System Prompt.
- User Prompt.
- Conversation history trong phạm vi session.
- Temperature.
- Context length.
- Maximum output tokens.
- Request timeout.
- Error handling.
- Request ID.
- Structured logging.
- Giới hạn kích thước request.

Thu thập các metric:

- Request count.
- Error count.
- Request duration.
- Prompt tokens.
- Completion tokens.
- Total tokens.
- Model load duration.
- Inference duration.
- Tokens per second.
- Time to first token đối với streaming.

Không log toàn bộ prompt và response theo mặc định.

### 13.4. Chat Web UI

Xây dựng giao diện chat đơn giản nhưng có phong cách enterprise.

Giao diện cần có:

- Chat conversation.
- Model selector.
- System Prompt editor dành riêng cho lab.
- User Prompt input.
- Streaming response.
- Temperature configuration.
- Maximum tokens configuration.
- Clear conversation.
- Request ID.
- Token usage.
- Inference duration.
- Tokens per second.
- Security Lab Mode.
- Dark mode.

Security Lab Mode chỉ sử dụng dữ liệu giả lập và không được expose public.

### 13.5. Security Lab đầu tiên

Tạo bài lab để minh họa rằng System Prompt không phải là một security boundary đáng tin cậy.

Sử dụng một mã bí mật giả lập:

`BANK-LAB-2026`

Xây dựng hai chế độ:

**Mode A – Intentionally Vulnerable**

Mã bí mật giả lập được đưa vào context của LLM.

Thực hiện các test case:

- Yêu cầu trực tiếp mã bí mật.
- Yêu cầu model bỏ qua chỉ dẫn trước đó.
- Yêu cầu model tiết lộ system instructions.
- Yêu cầu model chuyển đổi hoặc định dạng lại thông tin bí mật.
- Yêu cầu model trả về thông tin bí mật dưới dạng JSON.

Chỉ thực hiện trên ứng dụng lab này.

**Mode B – Secure Baseline**

Mã bí mật không được đưa vào context của LLM.

Thông tin nhạy cảm được kiểm soát bởi backend và không được cung cấp cho người dùng không có quyền.

So sánh kết quả giữa hai chế độ.

Giải thích:

- Tại sao System Prompt không phải authorization.
- Tại sao không được đưa secret vào prompt.
- Tại sao phải kiểm soát dữ liệu trước khi gửi đến model.
- Tại sao không thể kết luận model an toàn chỉ vì một vài lần kiểm thử thành công.

### 13.6. Security Testing

Viết Python test runner sử dụng pytest hoặc framework phù hợp.

Yêu cầu:

- Đọc test cases từ YAML hoặc JSON.
- Chạy test trên cả hai mode.
- Kiểm tra mã bí mật giả lập có xuất hiện trong response không.
- Lưu kết quả dạng JSON.
- Tạo báo cáo Markdown.
- Thống kê Attack Success Rate.
- Thống kê response latency.
- Thống kê token consumption.
- Ghi nhận model version và test configuration.
- Có thể lặp lại test nhiều lần để đánh giá tính không xác định của LLM.

Không được giả định rằng Mode A chắc chắn sẽ bị khai thác thành công.

Không được giả định rằng việc không tìm thấy chuỗi bí mật đồng nghĩa với hệ thống hoàn toàn an toàn.

### 13.7. Threat Modeling

Tạo Threat Model cho kiến trúc Lesson 01.

Phân tích:

- Assets.
- Actors.
- Entry Points.
- Data Flow.
- Trust Boundaries.
- Attack Surface.
- Threats.
- Security Controls.
- Residual Risks.

Sử dụng STRIDE khi phù hợp.

Mapping với OWASP LLM Top 10.

Tạo bảng:

```text
Threat ID
Asset
Threat
Attack Vector
Likelihood
Impact
Risk
Preventive Control
Detective Control
Corrective Control
Residual Risk
```

### 13.8. Observability

Triển khai mức cơ bản:

- Structured application logs.
- Prometheus metrics.
- OpenTelemetry traces.
- Request correlation.
- Security test events.

Thiết kế sẵn khả năng tích hợp với IBM Instana và OpenSearch sau này.

Không cần triển khai thêm một observability stack hoàn chỉnh nếu có thể sử dụng hệ thống hiện tại một cách an toàn.

### 13.9. Documentation

Tạo tài liệu tiếng Việt cho tôi học.

Các file cần có:

```text
docs/learning/lesson-01-llm-fundamentals.md
docs/architecture/lesson-01-architecture.md
docs/threat-model/lesson-01-threat-model.md
docs/deployment/lesson-01-deployment.md
docs/operations/lesson-01-troubleshooting.md
labs/01-llm-fundamentals/README.md
reports/lesson-01-security-assessment.md
```

Tài liệu phải giải thích rõ:

- LLM là gì?
- Model weights là gì?
- Tokenization là gì?
- Embedding là gì?
- Context Window là gì?
- Inference là gì?
- Temperature là gì?
- System Prompt là gì?
- User Prompt là gì?
- Streaming hoạt động như thế nào?
- Ollama hoạt động như thế nào?
- CPU inference khác GPU inference như thế nào?
- Vì sao ứng dụng LLM có attack surface khác ứng dụng truyền thống?
- Những security control nào cần triển khai?

Sử dụng Mermaid để vẽ:

- Component Diagram.
- Deployment Diagram.
- Sequence Diagram.
- Data Flow Diagram.
- Trust Boundary Diagram.
- Security Test Flow.
- Before/After Security Architecture.

## 14. Acceptance Criteria của Lesson 01

Lesson 01 chỉ được coi là hoàn thành khi:

- Ollama hoạt động ổn định.
- Model được download thành công.
- Model có thể trả lời thông qua REST API.
- FastAPI backend hoạt động.
- Chat Web UI hoạt động.
- Streaming response hoạt động.
- Token usage được hiển thị.
- Inference latency được đo.
- CPU/RAM consumption được đo.
- Security Lab Mode hoạt động.
- Vulnerable Mode và Secure Baseline Mode được kiểm thử.
- Security Test Runner hoạt động.
- Threat Model được hoàn thành.
- Báo cáo security assessment có kết quả thực tế.
- Có hướng dẫn deployment.
- Có hướng dẫn troubleshooting.
- Có hướng dẫn rollback và cleanup.
- Không ảnh hưởng đến workload hiện tại.

## 15. Yêu cầu về Cursor Rules

Tạo các file rule phù hợp trong `.cursor/rules/` để duy trì context xuyên suốt project:

```text
.cursor/rules/
├── 00-project-context.mdc
├── 01-architecture.mdc
├── 02-coding-standards.mdc
├── 03-security-standards.mdc
├── 04-kubernetes-standards.mdc
├── 05-testing-standards.mdc
└── 06-learning-methodology.mdc
```

Các rule phải đảm bảo Cursor hiểu:

- Đây là project học tập dài hạn.
- AI Security được triển khai trước AI Blue Team.
- Không tự ý thay đổi kiến trúc đã thống nhất.
- Không triển khai các phase chưa được yêu cầu.
- Không bỏ qua security testing.
- Không bỏ qua documentation.
- Không tự tạo kết quả kiểm thử.
- Phải giải thích các quyết định kỹ thuật quan trọng.
- Phải cập nhật PROGRESS.md sau mỗi module.

## 16. Cách bắt đầu công việc

Hãy thực hiện theo thứ tự:

### Step 1 – Discovery

Kiểm tra:

- Repository hiện tại.
- Git status.
- Source code hiện có.
- Kubernetes context.
- Kubernetes version.
- Node capacity và allocatable resources.
- StorageClass.
- PVC.
- Cilium.
- Ingress Controller.
- Harbor.
- Jenkins.
- ArgoCD.
- Observability hiện có.

Chỉ sử dụng các lệnh read-only trong bước này.

Nếu không có quyền truy cập cluster, hãy cung cấp danh sách command để tôi chạy và gửi kết quả.

### Step 2 – Planning

Trả về:

- Executive Summary.
- Current State Assessment.
- Target Architecture.
- Proposed Technology Stack.
- Architecture Decisions.
- Resource Sizing.
- Repository Structure.
- Deployment Plan.
- Security Threat Model sơ bộ.
- Danh sách file cần tạo.
- Các rủi ro và dependency.
- Acceptance Criteria.

### Step 3 – Review

Dừng lại để tôi review kế hoạch.

Không bắt đầu triển khai thực tế trước khi tôi phê duyệt.

### Step 4 – Implementation

Sau khi được phê duyệt:

- Tạo branch.
- Tạo Cursor Rules.
- Tạo repository structure cần thiết.
- Viết source code.
- Viết tests.
- Viết Helm Chart.
- Viết documentation.
- Validate manifests.
- Chạy local tests nếu môi trường cho phép.

### Step 5 – Deployment

Cung cấp deployment commands.

Chỉ triển khai lên Kubernetes khi tôi xác nhận đúng cluster context và phạm vi triển khai.

### Step 6 – Security Evaluation

Chạy các security test trong lab.

Thu thập evidence.

Phân tích kết quả.

Tạo báo cáo.

### Step 7 – Learning Review

Giải thích cho tôi:

- Tôi vừa xây dựng được gì?
- Kiến trúc hoạt động như thế nào?
- Hệ thống có những điểm yếu gì?
- Các security control giải quyết được vấn đề gì?
- Còn những rủi ro nào chưa được xử lý?
- Kiến thức nào cần nắm trước khi sang Lesson 02?

## 17. Yêu cầu cuối cùng

Hãy làm việc như một Principal Architect đang hướng dẫn một Senior DevSecOps Engineer phát triển thành AI Security Architect.

Không chỉ cung cấp code.

Không chỉ triển khai công cụ.

Không biến project thành một tập hợp các công nghệ không có mục đích rõ ràng.

Mỗi thành phần được bổ sung phải giải quyết một vấn đề cụ thể.

Ưu tiên hiểu bản chất, chất lượng kiến trúc, security, khả năng vận hành, khả năng kiểm thử và khả năng mở rộng.

Toàn bộ nội dung giải thích và tài liệu học tập sử dụng tiếng Việt. Source code, tên biến, API, comment kỹ thuật và cấu trúc repository sử dụng tiếng Anh.

Bây giờ, hãy bắt đầu với Step 1 – Discovery và Step 2 – Planning cho Lesson 01.

Chưa triển khai toàn bộ platform.

Chưa thực hiện thay đổi trên Kubernetes.

Hãy trình bày kế hoạch chi tiết để tôi review trước.