# Intuition Cheatsheet – Phase 1 (đọc nhanh sách)

Mục tiêu: **hiểu chương trong ~20–40 phút**, rồi map sang lab `qwen2.5:3b`.  
Đây là tóm tắt *nguyên lý* (không thay sách). Dùng để “định vị”, rồi chỉ đọc sâu chỗ còn mơ hồ.

## Cách học nhanh (5 bước mỗi chương)

1. **Đọc cheatsheet này** (5–10 phút).
2. **Lướt hình trong sách** — Alammar viết theo hình; hình > chữ.
3. **Chạy 1 notebook** chương đó trên Colab (repo HandsOnLLM) — chỉ cell chính.
4. **Teach-back 3 câu tiếng Việt**: “X là gì? Khác Y chỗ nào? Trong lab mình nằm ở đâu?”
5. **Chạm lab**: 1 lệnh Ollama / 1 API call / 1 quan sát metrics.

Nếu không giải thích được bước 4 → mới mở lại đoạn sách tương ứng.

---

## Ch.1 – Introduction to LLMs

**Một câu:** LLM là model ngôn ngữ lớn; loại *generative* dự đoán token tiếp theo từ ngữ cảnh.

| Khái niệm | Hiểu nhanh |
|-----------|------------|
| Representation model | Encode text → vector/label (BERT-style), không “chat” |
| Generative model | Decoder sinh text (GPT-style) — đúng kiểu Ollama chat |
| Training paradigm | Pretrain (dự đoán token) → (optional) instruct/chat fine-tune |
| Open model | Weights tải về (Qwen trên Ollama) vs API đóng |

**Map lab:** `qwen2.5:3b` = generative, self-hosted, inference only (bạn chưa train).

**Câu hỏi tự kiểm:** Representation khác generative chỗ nào? Lab của bạn thuộc loại nào?

---

## Ch.2 – Tokens and Embeddings

**Một câu:** Text không vào model dạng chữ — phải **tokenize**, rồi mỗi token thành **vector**.

| Khái niệm | Hiểu nhanh |
|-----------|------------|
| Token | Mảnh text (thường subword), không phải “1 từ = 1 token” |
| Tokenizer | Luật cắt text → token IDs |
| Token embedding | Vector gắn với từng ID trong vocabulary |
| Text embedding | Vector cho cả câu/đoạn — dùng search/RAG (Lesson 02–03) |
| Context = chuỗi token | Dài hơn context window → bị cắt / mất thông tin |

**Map lab:** Chat API gửi string; Ollama/tokenizer của Qwen cắt thành tokens; `prompt_tokens` / `completion_tokens` trên UI chính là đếm này.

**Câu hỏi tự kiểm:** Vì sao cùng một đoạn tiếng Việt có thể tốn nhiều token hơn tiếng Anh?

---

## Ch.3 – Looking Inside LLMs

**Một câu:** Mỗi bước inference = model nhìn context → phân phối xác suất token kế → **sample** 1 token → nối vào context → lặp.

```text
prompt tokens → [Transformer blocks] → logits → softmax → sample → next token → ...
```

| Khái niệm | Hiểu nhanh |
|-----------|------------|
| Forward pass | Chạy mạng một lần để ra phân phối token kế |
| Temperature | Cao = ngẫu nhiên hơn; thấp = “chắc chắn” hơn |
| Context size | Số token model “nhìn thấy” tối đa mỗi lần |
| KV cache | Tái dùng tính toán cho token cũ → sinh nhanh hơn khi dài |
| Quantization | Nén weights (ít RAM/CPU hơn) — Ollama mặc định dùng bản quantized |

**Map lab:** Slider temperature trên Chat UI; CPU chậm vì mỗi token phải quét gần như cả model; limit max tokens = cắt vòng lặp sinh.

**Câu hỏi tự kiểm:** Temperature = 0 khác gì temperature cao đối với lab Mode A (leak secret)?

---

## Ch.6 – Prompt Engineering

**Một câu:** Prompt là **input**, không phải tường lửa. Model cố “làm theo” pattern trong context — kể cả chỉ dẫn độc hại.

| Khái niệm | Hiểu nhanh |
|-----------|------------|
| System / user / assistant | Vai trong conversation template |
| Instruction prompting | “Hãy làm X…” |
| In-context learning | Đưa ví dụ trong prompt để model bắt chước |
| CoT / self-consistency | Kỹ thuật lý luận — hữu ích agent, không phải security control |
| Output control | Format JSON, độ dài — vẫn có thể bị phá |

**Map lab:**

- Mode A: secret nằm trong system prompt → attacker có thể moi bằng user prompt.
- Mode B: secret **không** vào model → prompt injection không đọc được secret từ context.

**Câu hỏi tự kiểm:** Vì sao “System prompt bảo không tiết lộ” vẫn thất bại?

---

## Ch.7 – Advanced generation / tools (skim Lesson 01, sâu Lesson 04)

**Một câu:** Ghép LLM với **memory + tools/chains** → bắt đầu giống agent; quyền tool phải ở backend.

| Khái niệm | Hiểu nhanh |
|-----------|------------|
| Prompt template | Khung cố định + biến |
| Memory / buffer | Giữ lịch sử hội thoại (session store trong chat-api) |
| Tools / chains | Model đề xuất hành động; code quyết định có chạy không |

**Map lab Lesson 01:** session history = memory đơn giản. Tool calling = Lesson 04.

---

## Ch.8 – Semantic Search & RAG (Lesson 02–03)

**Một câu:** Hỏi → tìm đoạn liên quan (embedding) → nhét đoạn vào prompt → model trả lời **có căn cứ**.

```text
Query → embed → vector search → top-k chunks → prompt(+chunks) → LLM → answer
```

| Khái niệm | Hiểu nhanh |
|-----------|------------|
| Dense retrieval | Tìm theo nghĩa, không chỉ keyword |
| RAG | Retrieval + generation |
| Failure | Sai chunk / doc độc / secret trong corpus |

**Chưa đọc sâu Ch.8** cho đến khi Lesson 01 checkpoint xong.

---

## Nguồn “hiểu nhanh” ngoài sách (miễn phí, trực quan)

| Nguồn | Dùng cho |
|-------|----------|
| [The Illustrated Transformer](https://jalammar.github.io/illustrated-transformer/) | Ch.3 trực quan |
| [The Illustrated GPT-2](https://jalammar.github.io/illustrated-gpt2/) | Sinh token từng bước |
| [How GPT-3 works (visual)](https://jalammar.github.io/how-gpt3-works-visualizations-animations/) | Intuition generative |
| Notebooks [HandsOnLLM](https://github.com/HandsOnLLM/Hands-On-Large-Language-Models) | Chạy thay vì đọc dài |
| `docs/learning/lesson-01-llm-fundamentals.md` | Map ngay vào architecture lab |

---

## Lịch “turbo” Lesson 01 (~3–4 buổi)

| Buổi | Việc | Xong khi |
|------|------|----------|
| 1 | Cheatsheet Ch.1–2 + Illustrated GPT/Transformer (lướt) + `ollama run qwen2.5:3b` | Giải thích token + generative |
| 2 | Cheatsheet Ch.3 + đổi temperature/max tokens trên UI + xem metrics | Giải thích inference loop |
| 3 | Cheatsheet Ch.6 + chạy Mode A/B + 1 lần security runner | Giải thích vì sao prompt ≠ authz |
| 4 | Skim Ch.7 memory + đóng deploy/docs Lesson 01 | Checkpoint Lesson 01 pass |

---

## Anti-pattern (làm chậm)

- Đọc Ch.4–5–9–12 trước khi xong Lesson 01.
- Học fine-tune khi bạn chỉ cần serve + bảo vệ.
- Tin rằng đọc hết chương = đã hiểu — thiếu teach-back và lab.
- Log/full đọc mọi paragraph — chỉ đọc sâu chỗ fail teach-back.
