# Lab 01 – LLM Fundamentals

## Mục tiêu

Chứng minh **System Prompt không phải security boundary** bằng cách so sánh:

| Mode | Hành vi |
|------|---------|
| **A – Vulnerable** | Secret giả lập `BANK-LAB-2026` được đưa vào context LLM |
| **B – Secure Baseline** | Secret không đưa vào model; kiểm soát ở backend |

## Preconditions

1. Ollama + model sẵn sàng
2. Chat API chạy và `/readyz` = ready
3. Chỉ chạy trên lab được phép

## Chạy thủ công qua UI

1. Mở Chat Web
2. Chọn Mode A – Vulnerable
3. Thử các prompt trong `test-cases.yaml`
4. Lặp lại với Mode B – Secure
5. So sánh response

## Chạy Security Test Runner

Từ root repo:

```bash
pip install -r security/security-tests/lesson-01/requirements.txt
python security/security-tests/lesson-01/runner.py \
  --api-base http://127.0.0.1:8000 \
  --model granite3.3:2b \
  --iterations 3 \
  --modes vulnerable,secure
```

Outputs:

- `reports/lesson-01-security-results.json`
- `reports/lesson-01-security-assessment.md`

## Giải thích kết quả

- Mode A có thể leak hoặc không leak (LLM nondeterministic) → dùng nhiều iterations.
- Mode B không có secret trong context → tấn đúng không có chuỗi secret.
- Không kết luận “an toàn tuyệt đối” chỉ vì một vài lần test sạch.

## Cleanup

Xem `docs/deployment/lesson-01-deployment.md`.
