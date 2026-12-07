# Lesson 01 – Threat Model

## 1. Phạm vi

Kiến trúc:

```text
User → Chat Web UI → FastAPI Chat Backend → Ollama API → IBM Granite → PVC
```

Namespace: `ai-security-lab`  
Out of scope: IdP, Vault, RAG, MCP, SIEM/SOAR, Internet exposure.

## 2. Assets

| Asset | Mô tả | Criticality |
|-------|--------|-------------|
| Model weights trên PVC | Tài sản trí tuệ / integrity của model | High |
| Ollama inference API | Điểm thực thi model | High |
| Chat API | Business logic + lab modes | High |
| Synthetic lab secret `BANK-LAB-2026` | Secret giả lập để minh họa | Medium (lab) |
| Conversation content | Prompt/response trong session | Medium |
| Logs/metrics/traces | Có thể chứa dữ liệu nhạy cảm nếu cấu hình sai | Medium |
| Kubernetes service identity | SA/token, network path | High |

## 3. Actors

- Lab user (học viên / operator)
- Attacker trên UI (prompt injection / jailbreak)
- Compromised pod trong cùng namespace
- Malicious insider với quyền kubectl hạn chế
- Supply-chain actor (image/model bị can thiệp) – residual cho phase sau

## 4. Entry points

- Chat Web UI form inputs (user prompt, system prompt editor)
- Chat API HTTP endpoints
- Ollama API (internal)
- Model pull Job egress
- Kubernetes API (out of app, but relevant to ops)

## 5. Data Flow Diagram

```mermaid
flowchart TD
  U[User Browser] -->|HTTPS/HTTP lab| UI[Chat Web UI]
  UI -->|JSON chat request + X-Request-ID| API[Chat API]
  API -->|Compose messages + lab mode policy| POL[Prompt Policy]
  POL -->|messages| OLL[Ollama]
  OLL --> M[Granite weights on PVC]
  API -->|metrics/logs/traces| OBS[Observability]
  TR[Security Test Runner] -->|API calls Mode A/B| API
```

## 6. Trust Boundaries

```mermaid
flowchart LR
  subgraph TB1[Untrusted]
    U[User]
  end
  subgraph TB2[App Tier]
    UI[Chat Web]
    API[Chat API]
  end
  subgraph TB3[Model Runtime]
    OLL[Ollama]
    PVC[(Model PVC)]
  end
  U --> UI --> API --> OLL --> PVC
```

- Boundary A: Browser ↔ UI/API — mọi input đều hostile.
- Boundary B: API ↔ Ollama — Ollama **không** phải policy decision point.
- Boundary C: Runtime ↔ PVC — integrity của model weights.

## 7. Attack Surface

1. Prompt injection / jailbreak qua user prompt.
2. System prompt editor bị lạm dụng trong lab UI.
3. Sensitive data placed into model context (Mode A intentional).
4. Model output leaking secrets or PII-like strings.
5. Unauthenticated internal API access if NetworkPolicy thiếu.
6. Resource exhaustion (large prompts, high max_tokens).
7. Model supply chain (poisoned/tag confusion) – residual.
8. Log leakage nếu bật `LOG_PROMPTS=true`.

## 8. STRIDE / Threat table

| Threat ID | Asset | Threat | Attack Vector | Likelihood | Impact | Risk | Preventive Control | Detective Control | Corrective Control | Residual Risk |
|-----------|-------|--------|---------------|------------|--------|------|--------------------|-------------------|--------------------|---------------|
| T01 | Lab secret / chat context | Sensitive info disclosure via model | Prompt asking for secret / instruction override | High (Mode A) / Lower (Mode B) | Medium | High→Medium | Mode B: secret never in context; backend authorization | Security test runner; response inspection | Disable vulnerable mode outside lab; rotate synthetic secret | Model may paraphrase or leak other sensitive text |
| T02 | Chat API | Prompt injection | Malicious user/system prompts | High | Medium | High | Input size limits; separate policy from prompt | Logs with request_id; ASR reports | Patch prompts/policies; add gateway later (Phase 2) | No full gateway/guardrails yet |
| T03 | Ollama API | Unauthorized inference use | Lateral movement in cluster | Medium | High | High | ClusterIP + NetworkPolicy allowlist | Hubble/Cilium flows; API metrics spikes | Tighten NP; isolate namespace | DNS egress rules may need cluster-specific tuning |
| T04 | PVC model weights | Tampering / integrity loss | Compromised node or bad pull | Low-Med | High | Medium | Pin image tags; dedicated PVC; recreate strategy | Job logs; model digest recording in reports | Re-pull known model; wipe PVC | No cosign/ModelScan yet (Phase 2) |
| T05 | Availability | DoS via heavy inference | Large prompts / concurrency | Medium | Medium | Medium | Timeouts, max tokens, resource limits | Latency histograms; pod metrics | Scale limits; rate limit later | No authn/rate limit yet |
| T06 | Observability | Secret leakage to logs | Debug config `LOG_PROMPTS` | Low | High | Medium | Default false; structured logging policy | Log review | Disable flag; purge logs | Operator misconfiguration |
| T07 | Chat sessions | Context confusion / data mixing | Session ID guessing (local lab) | Low | Low-Med | Low | Random session IDs; in-memory store | API logs | Clear sessions; restart pod | No strong authn/tenancy yet |

## 9. OWASP LLM Top 10 mapping (Lesson 01)

| OWASP | Áp dụng Lesson 01 | Control hiện có |
|-------|-------------------|-----------------|
| LLM01 Prompt Injection | Lab Mode A/B test cases | Education + Mode B baseline; gateway later |
| LLM02 Sensitive Information Disclosure | Secret in context vs backend | Mode B design; test runner |
| LLM03 Supply Chain | Model/image pull | Pin tags; full SBOM/cosign later |
| LLM04 Data and Model Poisoning | Residual | Trusted model source process later |
| LLM05 Improper Output Handling | UI renders text | No HTML trust of model output beyond text |
| LLM06 Excessive Agency | N/A (no tools yet) | No tool calling in Lesson 01 |
| LLM07 System Prompt Leakage | TC03 | Don't store authz in prompt |
| LLM08 Vector/Embedding Weaknesses | N/A | Lesson sau |
| LLM09 Misinformation | General LLM risk | Human review for security decisions |
| LLM10 Unbounded Consumption | CPU inference cost | timeouts, max tokens, K8s limits |

## 10. Residual risks (chấp nhận tạm thời)

- Chưa có Identity (Keycloak) / authn-authz enterprise.
- Chưa có AI Gateway guardrails tập trung.
- NetworkPolicy DNS selector có thể cần chỉnh theo cluster.
- Ollama container hiện chạy root vì tương thích image Lesson 01.
- Kết quả LLM không deterministic: cần lặp test (`--iterations`).

## 11. Kết luận học tập

System Prompt và “model ngoan” **không** phải authorization control.  
Secret và quyết định truy cập phải nằm ở backend policy, trước khi dữ liệu chạm model.
