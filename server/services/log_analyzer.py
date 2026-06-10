"""Lightweight log file analysis for .txt, .log, and .csv uploads."""

from __future__ import annotations

import csv
import io
import re
from collections import Counter
from typing import Any


ERROR_PATTERNS = [
    re.compile(r"\b(ERROR|FATAL|CRITICAL|SEVERE)\b", re.IGNORECASE),
    re.compile(r"\b(exception|traceback|panic|segfault)\b", re.IGNORECASE),
    re.compile(r"\b(failed|failure|denied|refused|timeout|timed out)\b", re.IGNORECASE),
]

WARNING_PATTERNS = [
    re.compile(r"\b(WARN|WARNING)\b", re.IGNORECASE),
    re.compile(r"\b(degraded|retry|slow|latency|backoff)\b", re.IGNORECASE),
]

CRITICAL_PATTERNS = [
    re.compile(r"\b(CRITICAL|FATAL|PANIC|EMERGENCY)\b", re.IGNORECASE),
    re.compile(r"\b(out of memory|oom|disk full|no space left)\b", re.IGNORECASE),
    re.compile(r"\b(connection reset|service unavailable|503|502|500)\b", re.IGNORECASE),
]

ANOMALY_PATTERNS = [
    re.compile(r"\b(anomaly|unusual|spike|surge|abnormal)\b", re.IGNORECASE),
    re.compile(r"\b(unexpected|irregular|deviation)\b", re.IGNORECASE),
]


def _sample_lines(content: str, limit: int = 5) -> list[str]:
    samples: list[str] = []
    for line in content.splitlines():
        stripped = line.strip()
        if stripped:
            samples.append(stripped[:240])
        if len(samples) >= limit:
            break
    return samples


def _match_lines(content: str, patterns: list[re.Pattern[str]], limit: int = 25) -> list[str]:
    matches: list[str] = []
    for line in content.splitlines():
        stripped = line.strip()
        if not stripped:
            continue
        if any(p.search(stripped) for p in patterns):
            matches.append(stripped[:240])
        if len(matches) >= limit:
            break
    return matches


def _csv_message_column(headers: list[str]) -> int | None:
    candidates = ("message", "log", "text", "description", "event", "detail")
    lowered = [h.lower() for h in headers]
    for candidate in candidates:
        if candidate in lowered:
            return lowered.index(candidate)
    return None


def analyze_log_content(content: str, filename: str) -> dict[str, Any]:
    """Analyze log content and return categorized findings."""
    normalized = content.replace("\r\n", "\n")
    lines = [line for line in normalized.splitlines() if line.strip()]
    total_lines = len(lines)

    if filename.lower().endswith(".csv"):
        reader = csv.reader(io.StringIO(normalized))
        rows = list(reader)
        if rows:
            headers = rows[0]
            msg_idx = _csv_message_column(headers)
            if msg_idx is not None:
                csv_messages = [
                    row[msg_idx]
                    for row in rows[1:]
                    if len(row) > msg_idx and row[msg_idx].strip()
                ]
                normalized = "\n".join(csv_messages)
                lines = csv_messages
                total_lines = len(lines)

    errors = _match_lines(normalized, ERROR_PATTERNS)
    warnings = _match_lines(normalized, WARNING_PATTERNS)
    critical = _match_lines(normalized, CRITICAL_PATTERNS)
    anomalies = _match_lines(normalized, ANOMALY_PATTERNS)

    tokens = re.findall(r"[A-Za-z][A-Za-z0-9_-]{3,}", normalized.lower())
    frequent = Counter(tokens).most_common(8)
    if not anomalies and frequent:
        top_token, count = frequent[0]
        if count >= max(3, total_lines // 20):
            anomalies = [f"Repeated token '{top_token}' appears {count} times"]

    return {
        "filename": filename,
        "totalLines": total_lines,
        "detectedErrors": errors,
        "warnings": warnings,
        "criticalPatterns": critical,
        "anomalies": anomalies,
        "samples": _sample_lines(normalized),
        "summary": {
            "errorCount": len(errors),
            "warningCount": len(warnings),
            "criticalCount": len(critical),
            "anomalyCount": len(anomalies),
        },
    }
