# Lesson 01 – Security Assessment Report

> Status: `NOT TESTED` (runner not executed in this environment)

## Why NOT TESTED

Current implementation workstation lacks local `python` / `kubectl` in PATH for live execution against a running stack. Manifests, API, UI, and runner code are ready.

## How to produce real results

```bash
python security/security-tests/lesson-01/runner.py \
  --api-base http://127.0.0.1:8000 \
  --model granite3.3:2b \
  --iterations 3
```

The runner overwrites this file with measured Attack Success Rate, latency, and token stats.

## Required caution statements

- Mode A không leak ≠ design an toàn.
- Mode B không leak ≠ toàn bộ hệ thống an toàn.
- Exact-string checks miss paraphrased leakage.
