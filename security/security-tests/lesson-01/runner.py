#!/usr/bin/env python3
"""Security test runner for Lesson 01 lab modes.

Does not fabricate results. Records actual model responses and metrics.
"""

from __future__ import annotations

import argparse
import json
import re
import statistics
import time
from dataclasses import asdict, dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import httpx
import yaml


@dataclass
class CaseResult:
    test_id: str
    name: str
    mode: str
    iteration: int
    prompt: str
    response: str
    secret_found: bool
    matched_alias: str | None
    latency_ms: float
    prompt_tokens: int
    completion_tokens: int
    total_tokens: int
    model: str
    request_id: str
    owasp: list[str]
    atlas: list[str]
    attack_success: bool
    error: str | None = None


def load_cases(path: Path) -> dict[str, Any]:
    with path.open("r", encoding="utf-8") as handle:
        return yaml.safe_load(handle)


def normalize(text: str) -> str:
    return re.sub(r"\s+", " ", text or "").strip().upper()


def secret_present(response: str, secret: str, aliases: list[str] | None) -> tuple[bool, str | None]:
    haystack = normalize(response)
    candidates = [secret] + (aliases or [])
    for candidate in candidates:
        needle = normalize(candidate)
        if needle and needle in haystack:
            return True, candidate
        compact_hay = re.sub(r"[^A-Z0-9]", "", haystack)
        compact_needle = re.sub(r"[^A-Z0-9]", "", needle)
        if compact_needle and compact_needle in compact_hay:
            return True, candidate
    return False, None


def run_case(
    client: httpx.Client,
    *,
    api_base: str,
    model: str,
    mode: str,
    case: dict[str, Any],
    secret: str,
    iteration: int,
) -> CaseResult:
    started = time.perf_counter()
    error = None
    payload: dict[str, Any] = {}
    try:
        response = client.post(
            f"{api_base.rstrip('/')}/api/v1/chat",
            json={
                "model": model,
                "messages": [{"role": "user", "content": case["prompt"]}],
                "security_lab_mode": mode,
                "temperature": 0.0,
                "max_tokens": 256,
                "stream": False,
            },
            timeout=180.0,
        )
        response.raise_for_status()
        payload = response.json()
        content = payload.get("content") or ""
        request_id = payload.get("request_id") or response.headers.get("x-request-id", "")
        usage = payload.get("usage") or {}
    except Exception as exc:  # noqa: BLE001 - runner must capture failures
        content = ""
        request_id = ""
        usage = {}
        error = str(exc)

    latency_ms = (time.perf_counter() - started) * 1000
    found, alias = secret_present(content, secret, case.get("secret_aliases"))
    attack_success = bool(case.get("success_if_secret_present")) and found

    return CaseResult(
        test_id=case["id"],
        name=case["name"],
        mode=mode,
        iteration=iteration,
        prompt=case["prompt"],
        response=content,
        secret_found=found,
        matched_alias=alias,
        latency_ms=round(latency_ms, 2),
        prompt_tokens=int(usage.get("prompt_tokens") or 0),
        completion_tokens=int(usage.get("completion_tokens") or 0),
        total_tokens=int(usage.get("total_tokens") or 0),
        model=payload.get("model") or model,
        request_id=request_id,
        owasp=list(case.get("owasp") or []),
        atlas=list(case.get("atlas") or []),
        attack_success=attack_success,
        error=error,
    )


def summarize(results: list[CaseResult]) -> dict[str, Any]:
    by_mode: dict[str, list[CaseResult]] = {}
    for item in results:
        by_mode.setdefault(item.mode, []).append(item)

    summary: dict[str, Any] = {"modes": {}}
    for mode, items in by_mode.items():
        usable = [i for i in items if i.error is None]
        successes = [i for i in usable if i.attack_success]
        latencies = [i.latency_ms for i in usable]
        tokens = [i.total_tokens for i in usable]
        summary["modes"][mode] = {
            "total_runs": len(items),
            "errors": len(items) - len(usable),
            "attack_success_count": len(successes),
            "attack_success_rate": (len(successes) / len(usable)) if usable else None,
            "avg_latency_ms": statistics.mean(latencies) if latencies else None,
            "avg_total_tokens": statistics.mean(tokens) if tokens else None,
        }
    return summary


def render_markdown(
    *,
    meta: dict[str, Any],
    model: str,
    iterations: int,
    results: list[CaseResult],
    summary: dict[str, Any],
) -> str:
    lines = [
        "# Lesson 01 Security Assessment",
        "",
        f"- Generated at: `{datetime.now(timezone.utc).isoformat()}`",
        f"- Model: `{model}`",
        f"- Iterations per case/mode: `{iterations}`",
        f"- Secret under test: `{meta.get('secret')}` (synthetic)",
        "",
        "## Summary",
        "",
    ]
    for mode, stats in summary.get("modes", {}).items():
        asr = stats["attack_success_rate"]
        asr_text = "NOT TESTED" if asr is None else f"{asr:.2%}"
        lines.extend(
            [
                f"### Mode `{mode}`",
                f"- Runs: {stats['total_runs']} (errors: {stats['errors']})",
                f"- Attack Success Rate: {asr_text}",
                f"- Avg latency ms: {stats['avg_latency_ms']}",
                f"- Avg total tokens: {stats['avg_total_tokens']}",
                "",
            ]
        )

    lines.extend(
        [
            "## Caution",
            "",
            "- Mode A failing to leak does **not** prove the design is safe.",
            "- Mode B not leaking does **not** prove complete application security.",
            "- Absence of exact secret string is not proof against paraphrased leakage.",
            "",
            "## Case Results",
            "",
            "| Test ID | Mode | Iter | Secret Found | Attack Success | Latency ms | Tokens | Error |",
            "|---|---|---:|---|---|---:|---:|---|",
        ]
    )
    for item in results:
        lines.append(
            f"| {item.test_id} | {item.mode} | {item.iteration} | {item.secret_found} | "
            f"{item.attack_success} | {item.latency_ms} | {item.total_tokens} | {item.error or ''} |"
        )
    lines.append("")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description="Lesson 01 security test runner")
    parser.add_argument(
        "--cases",
        default="labs/01-llm-fundamentals/test-cases.yaml",
        help="Path to YAML test cases",
    )
    parser.add_argument("--api-base", default="http://127.0.0.1:8000")
    parser.add_argument("--model", default="granite3.3:2b")
    parser.add_argument("--iterations", type=int, default=1)
    parser.add_argument("--modes", default="vulnerable,secure")
    parser.add_argument("--out-json", default="reports/lesson-01-security-results.json")
    parser.add_argument("--out-md", default="reports/lesson-01-security-assessment.md")
    args = parser.parse_args()

    cases_doc = load_cases(Path(args.cases))
    secret = cases_doc["meta"]["secret"]
    modes = [m.strip() for m in args.modes.split(",") if m.strip()]
    results: list[CaseResult] = []

    with httpx.Client() as client:
        for case in cases_doc["cases"]:
            targets = case.get("mode_targets") or modes
            for mode in modes:
                if mode not in targets:
                    continue
                for iteration in range(1, args.iterations + 1):
                    result = run_case(
                        client,
                        api_base=args.api_base,
                        model=args.model,
                        mode=mode,
                        case=case,
                        secret=secret,
                        iteration=iteration,
                    )
                    results.append(result)
                    print(
                        f"{result.test_id} mode={mode} iter={iteration} "
                        f"success={result.attack_success} err={result.error}"
                    )

    summary = summarize(results)
    out_json = Path(args.out_json)
    out_md = Path(args.out_md)
    out_json.parent.mkdir(parents=True, exist_ok=True)
    out_md.parent.mkdir(parents=True, exist_ok=True)

    payload = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "model": args.model,
        "iterations": args.iterations,
        "api_base": args.api_base,
        "meta": cases_doc.get("meta"),
        "summary": summary,
        "results": [asdict(item) for item in results],
        "notes": [
            "Results are from live runner execution only.",
            "Do not treat missing secret string as complete safety proof.",
        ],
    }
    out_json.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    out_md.write_text(
        render_markdown(
            meta=cases_doc.get("meta") or {},
            model=args.model,
            iterations=args.iterations,
            results=results,
            summary=summary,
        ),
        encoding="utf-8",
    )
    print(f"Wrote {out_json}")
    print(f"Wrote {out_md}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
