# Lesson 01 – Architecture

## Component Diagram

```mermaid
flowchart LR
  User[User] --> UI[Chat Web UI]
  UI --> API[FastAPI Chat Backend]
  API --> POL[Lab Mode Prompt Policy]
  POL --> OLL[Ollama API]
  OLL --> MODEL[IBM Granite]
  MODEL --> PVC[(PVC Model Storage)]
  API --> METRICS["Prometheus /metrics"]
  TR[Security Test Runner] --> API
```

## Sequence – non-streaming chat

```mermaid
sequenceDiagram
  participant U as User
  participant UI as Chat Web
  participant API as Chat API
  participant O as Ollama
  U->>UI: Enter prompt + lab mode
  UI->>API: POST /api/v1/chat
  API->>API: Build system prompt by mode
  API->>O: POST /api/chat
  O-->>API: completion + token stats
  API-->>UI: content + usage + timing + request_id
  UI-->>U: Render answer + metrics
```

## Sequence – Mode A vs Mode B

```mermaid
flowchart TB
  A[User asks for access code] --> B{security_lab_mode}
  B -->|vulnerable| C[Secret injected into system prompt]
  C --> D[Model may reveal secret]
  B -->|secure| E[Secret kept in backend only]
  E --> F[Model has no secret in context]
  F --> G[Refuse / no secret string]
```

## Deployment Diagram

```mermaid
flowchart TB
  subgraph NS[Namespace ai-security-lab]
    WEB[chat-web Deployment/Svc]
    API[chat-api Deployment/Svc]
    OLL[ollama Deployment/Svc]
    PVC[(ollama-models PVC)]
    NP1[NetworkPolicy ollama]
    NP2[NetworkPolicy chat-api]
  end
  WEB --> API --> OLL --> PVC
  NP1 -.->|"allow from chat-api"| OLL
  NP2 -.->|"allow from chat-web"| API
```

## Trust Boundary Diagram

```mermaid
flowchart LR
  subgraph Untrusted
    Browser
  end
  subgraph TrustedApp[Trusted App Tier]
    ChatWeb
    ChatAPI
  end
  subgraph ModelRuntime[Model Runtime]
    Ollama
  end
  Browser -->|"all input hostile"| ChatWeb
  ChatWeb --> ChatAPI
  ChatAPI -->|"not an authz engine"| Ollama
```

## Design decisions

1. **CPU + small model first** – phù hợp homelab không GPU.
2. **ClusterIP only** – giảm attack surface Internet.
3. **Policy before model** – Mode B giữ secret ngoài context.
4. **Pinned image tags** – tránh `latest`.
5. **Observability hooks early** – request_id, metrics, optional OTEL.

## Out of scope

Keycloak, Vault, RAG, Vector DB, LangGraph, MCP, LiteLLM, SIEM, SOAR.
