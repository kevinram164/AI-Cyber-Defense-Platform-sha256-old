# Phase 1 – Reading Plan

Nguồn lý thuyết chính: **Hands-On Large Language Models** (Jay Alammar & Maarten Grootendorst, O’Reilly 2024) — file `Hands-On-Large-Language-Models.pdf`.

Nguồn thực hành: repo `AI-Cyber-Defense-Platform` (Ollama + FastAPI + labs).

Phương pháp mỗi lesson: **Understand (sách) → Build (lab) → Test / Defend / Detect** (docs security của repo).

> Sách chạy Colab/GPU; lab của bạn dùng **CPU + `qwen2.5:3b`**. Học nguyên lý từ sách, triển khai theo repo.

Muốn hiểu nhanh từng chương: [`book-intuition-cheatsheet-phase01.md`](book-intuition-cheatsheet-phase01.md) (intuition card + map lab, ~20–40 phút/chương).

---

## Tổng quan lộ trình đọc

| Lesson | Chủ đề repo | Sách (bắt buộc) | Sách (tuỳ chọn) | Bỏ qua / để sau |
|--------|-------------|-----------------|-----------------|-----------------|
| 01 | LLM, serving, inference, prompt lab | Ch.1, Ch.2 (tokenization), Ch.3, Ch.6 | Ch.7 (generation tools) | Ch.4–5, 9–12 |
| 02 | Embedding & vector | Ch.2 (embeddings sâu), phần embedding trong Ch.8 | Ch.10 (tạo embedding model) | Fine-tune Ch.11–12 |
| 03 | RAG | Ch.8 | Ch.7 (chains/memory) | Multimodal Ch.9 |
| 04 | AI Agent & tool calling | Ch.7 | Ch.6 (advanced prompting) | — |
| 05 | MCP | — (sách không có) | Spec MCP + docs repo | — |
| 06 | Observability | — (sách không có) | OTEL / Prometheus / Langfuse docs | — |

Thứ tự đọc sách theo Phase 1: **1 → 2 → 3 → 6 → 7 → 8** (không cần đọc tuần tự 4→5→9→12).

---

## Lesson 01 – LLM Architecture, Model Serving & Inference

**Mục tiêu:** hiểu LLM sinh token thế nào; serve bằng Ollama; thấy system prompt **không** phải authz.

### Đọc sách

| Thứ tự | Chương | Tập trung vào | Thời lượng gợi ý |
|--------|--------|---------------|------------------|
| 1 | **Ch.1** An Introduction to LLMs | Representation vs generative; training paradigm; open models | 1–2 buổi |
| 2 | **Ch.2** Tokens and Embeddings | Tokenizer, subword, token embeddings (bỏ qua Word2vec/recommendation nếu vội) | 1–2 buổi |
| 3 | **Ch.3** Looking Inside LLMs | Forward pass, sampling/temperature, context size, KV cache | 1–2 buổi |
| 4 | **Ch.6** Prompt Engineering | Instruction prompt, system vs user, in-context learning, output control | 1–2 buổi |
| 5 | **Ch.7** (skim) | Model I/O, quantized load, memory/conversation buffer | 0.5–1 buổi |

### Thực hành repo (song song)

1. `docs/learning/lesson-01-llm-fundamentals.md`
2. `docs/architecture/lesson-01-architecture.md`
3. Deploy Ollama → pull `qwen2.5:3b` → chat-api / chat-web
4. Lab Mode A/B + `security/security-tests/lesson-01/runner.py`
5. `docs/threat-model/lesson-01-threat-model.md`

### Checkpoint trước khi sang Lesson 02

- [ ] Giải thích được token, context window, temperature, inference
- [ ] Biết Ollama chỉ là runtime, không phải policy engine
- [ ] Mode A vs Mode B: secret trong/ngoài context
- [ ] Đo được latency / tok/s / CPU-RAM thực tế (không đoán)

---

## Lesson 02 – Embedding & Vector fundamentals

**Mục tiêu:** phân biệt token embedding vs sentence/document embedding; similarity; vector store khái niệm.

### Đọc sách

| Thứ tự | Chương | Tập trung vào |
|--------|--------|---------------|
| 1 | **Ch.2** (đọc lại phần embeddings) | Contextualized embeddings, text embeddings cho câu/tài liệu |
| 2 | **Ch.8** (phần Semantic Search đầu) | Dense retrieval, similarity — chưa cần full RAG pipeline |
| 3 | **Ch.10** (tuỳ chọn) | Contrastive learning — chỉ khi muốn hiểu *cách train* embedding |

### Bổ sung ngoài sách

- Distance metrics: cosine / dot product / L2
- Chunking basics (sẽ dùng ở Lesson 03)
- pgvector vs Qdrant (khái niệm; chưa bắt buộc deploy cả hai)

### Checkpoint

- [ ] Phân biệt embedding của tokenizer trong LLM vs embedding model dùng search
- [ ] Giải thích được “nearest neighbor” trong vector space
- [ ] Biết giới hạn: embedding không thay authorization

---

## Lesson 03 – RAG application

**Mục tiêu:** ingest → embed → retrieve → augment prompt → generate; thấy attack surface RAG.

### Đọc sách

| Thứ tự | Chương | Tập trung vào |
|--------|--------|---------------|
| 1 | **Ch.8** Semantic Search and RAG | Dense retrieval, reranking, RAG local, advanced RAG, evaluation |
| 2 | **Ch.7** (phần chains) | Prompt template / multi-step chain nếu map với pipeline RAG |
| 3 | **Ch.6** (ôn) | Grounding bằng context; hạn chế “model tự bịa” |

### Bổ sung ngoài sách (bảo mật — Phase 1 sơ bộ)

- Data isolation / tenant boundary
- Poisoned documents, prompt injection qua retrieved chunk
- Không đưa secret vào corpus hoặc context

### Checkpoint

- [ ] Vẽ được data flow RAG end-to-end
- [ ] Biết failure modes: hallucination dù có retrieve, wrong chunk, poisoned doc
- [ ] Có app RAG chạy trên lab với `qwen2.5:3b`

---

## Lesson 04 – AI Agent & Tool Calling

**Mục tiêu:** agent = LLM + tools + loop; tool calling phải có policy độc lập với model.

### Đọc sách

| Thứ tự | Chương | Tập trung vào |
|--------|--------|---------------|
| 1 | **Ch.7** Advanced Text Generation Techniques and Tools | Chains, tools/extensions, memory |
| 2 | **Ch.6** (advanced) | Chain-of-Thought, self-consistency — hữu ích khi agent “lý luận” |
| 3 | — | Sách **không** cover LangGraph / production agent security đủ sâu |

### Bổ sung ngoài sách

- ReAct / plan-and-execute (high level)
- Allowlist tools, human-in-the-loop, least privilege
- Không mount Docker socket; không cluster-admin cho agent

### Checkpoint

- [ ] Phân biệt chatbot vs agent
- [ ] Tool call do backend/policy quyết định, không tin lời model
- [ ] Có demo tool calling an toàn trên lab

---

## Lesson 05 – MCP Server/Client

**Mục tiêu:** hiểu Model Context Protocol như kênh tool/resource chuẩn hóa; threat model MCP.

### Đọc sách

- **Không có chương MCP** (sách 2024 trước khi MCP phổ biến rộng).

### Đọc thay thế (bắt buộc)

1. MCP specification / official concepts (architecture, hosts, clients, servers, tools, resources)
2. Docs lesson MCP trong repo (khi Lesson 05 được triển khai)
3. Ôn lại Lesson 04 (tool policy) — MCP là transport/contract, không thay authz

### Checkpoint

- [ ] Vẽ Host ↔ Client ↔ Server ↔ Tools/Resources
- [ ] Liệt kê rủi ro: confused deputy, over-broad tools, secret in tool output
- [ ] MCP server lab có allowlist + không quyền hệ thống mặc định

---

## Lesson 06 – Basic AI Observability (nâng cao)

**Mục tiêu:** logs / metrics / traces cho LLM; correlation; chuẩn bị Instana/OpenSearch.

### Đọc sách

- **Không có chương observability LLM.**

### Đọc thay thế (bắt buộc)

1. OpenTelemetry concepts (trace, span, baggage) — docs chính thức
2. Prometheus metric types (counter, histogram) cho latency & tokens
3. Langfuse (hoặc tương đương) — LLM tracing high level
4. Repo: `observability/README.md` + Lesson 01 metrics đã có

### Liên hệ Lesson 01

- Request ID, `/metrics`, structured logs đã có → Lesson 06 mở rộng: spans cho Ollama call, token histograms, security test events

### Checkpoint

- [ ] Mỗi chat request có `request_id` xuyên UI → API → Ollama
- [ ] Đo được TTFT, tok/s, error rate
- [ ] Không log full prompt/response mặc định
- [ ] Biết chỗ hook Instana/OpenSearch sau này

---

## Lịch học gợi ý (homelab / sau giờ làm)

| Tuần | Việc |
|------|------|
| 1–2 | Lesson 01: Ch.1–3 + Ch.6 + deploy/lab security |
| 3 | Lesson 02: Ch.2 (embeddings) + đầu Ch.8 |
| 4–5 | Lesson 03: Ch.8 full + build RAG |
| 6 | Lesson 04: Ch.7 + agent lab |
| 7 | Lesson 05: MCP spec + lab |
| 8 | Lesson 06: OTEL/metrics + harden observability |

Điều chỉnh nếu Lesson 01 runtime/security test còn pending — **ưu tiên đóng Lesson 01 trước khi đọc sâu Ch.8**.

---

## Phần sách để dành (không chặn Phase 1)

| Chương | Ghi chú |
|--------|---------|
| Ch.4 Text Classification | Hữu ích AIOps/classification sau; không chặn chat/RAG |
| Ch.5 Clustering & Topic Modeling | Tương tự |
| Ch.9 Multimodal | Ngoài phạm vi Phase 1 hiện tại |
| Ch.10–12 Fine-tuning | Phase sau / khi có GPU hoặc nhu cầu train rõ ràng |

---

## Nguyên tắc học (bám project)

1. Đọc xong một khối sách → implement hoặc verify trên lab ngay.
2. Mọi kết luận bảo mật phải dựa trên test thật (`NOT TESTED` nếu chưa chạy).
3. Model lab: **`qwen2.5:3b`** (fallback `qwen2.5:1.5b`).
4. Không nhảy Phase 2 (gateway, Keycloak, SIEM…) khi chưa xong fundamentals tương ứng.

Code notebook sách: https://github.com/HandsOnLLM/Hands-On-Large-Language-Models
