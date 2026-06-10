"""Extract structured root cause analysis from incident summaries."""

from __future__ import annotations

import re
from typing import Any


def _extract_bullet_items(text: str) -> list[str]:
    items: list[str] = []
    for line in text.splitlines():
        stripped = line.strip()
        if stripped.startswith(("- ", "* ", "• ")):
            items.append(re.sub(r"^[-*•]\s+", "", stripped))
        elif re.match(r"^\d+[\).\]]\s+", stripped):
            items.append(re.sub(r"^\d+[\).\]]\s+", "", stripped))
    return [item for item in items if item]


def _extract_section(summary: str, headings: list[str]) -> str:
    if not summary:
        return ""
    pattern = (
        r"(?:^|\n)#+\s*(?:"
        + "|".join(re.escape(h) for h in headings)
        + r")[^\n]*\n([\s\S]*?)(?=\n#+\s|\Z)"
    )
    match = re.search(pattern, summary, flags=re.IGNORECASE)
    return match.group(1).strip() if match else ""


def build_structured_rca(
    summary: str | None,
    suggestions: list[dict[str, Any]] | None = None,
) -> dict[str, Any]:
    """Build structured RCA output from existing incident summary and suggestions."""
    summary = summary or ""
    suggestions = suggestions or []

    cause_section = _extract_section(
        summary,
        ["root cause", "probable cause", "likely cause", "causes", "diagnosis"],
    )
    evidence_section = _extract_section(
        summary,
        ["evidence", "findings", "observations", "analysis"],
    )
    action_section = _extract_section(
        summary,
        ["recommendation", "remediation", "action", "next steps", "fix"],
    )
    reasoning_section = _extract_section(
        summary,
        ["summary", "reasoning", "conclusion", "overview"],
    )

    cause_items = _extract_bullet_items(cause_section) or _extract_bullet_items(summary)
    if not cause_items and summary:
        paragraphs = [p.strip() for p in summary.split("\n\n") if p.strip()]
        cause_items = paragraphs[:3]

    probable_causes = []
    for idx, item in enumerate(cause_items[:3]):
        confidence = max(55, 92 - idx * 12)
        probable_causes.append(
            {
                "rank": idx + 1,
                "cause": re.sub(r"\[\d+(?:,\s*\d+)*\]", "", item).strip(),
                "confidence": confidence,
            }
        )

    while len(probable_causes) < 3:
        probable_causes.append(
            {
                "rank": len(probable_causes) + 1,
                "cause": "Insufficient data — additional log and metric analysis recommended",
                "confidence": 25,
            }
        )

    evidence_items = _extract_bullet_items(evidence_section)
    if not evidence_items:
        evidence_items = [
            m.group(0)
            for m in re.finditer(
                r"`[^`]+`|(?:error|exception|timeout|failed|critical|warning)[^\n.]{0,120}",
                summary,
                flags=re.IGNORECASE,
            )
        ][:6]
    if not evidence_items and summary:
        evidence_items = [summary[:240].strip() + ("..." if len(summary) > 240 else "")]

    recommended_actions = _extract_bullet_items(action_section)
    if not recommended_actions and suggestions:
        recommended_actions = [
            s.get("title") or s.get("description") or ""
            for s in suggestions[:5]
            if s.get("title") or s.get("description")
        ]
    if not recommended_actions:
        recommended_actions = [
            "Review correlated alerts and recent deployments",
            "Validate service health metrics and error rates",
            "Apply targeted remediation based on confirmed root cause",
        ]

    reasoning_summary = reasoning_section or (
        summary[:500].strip() + ("..." if len(summary) > 500 else "")
    )

    overall_confidence = (
        round(sum(c["confidence"] for c in probable_causes[:3]) / 3)
        if probable_causes
        else 0
    )

    return {
        "probableCauses": probable_causes[:3],
        "confidenceScore": overall_confidence,
        "evidenceUsed": evidence_items[:8],
        "recommendedActions": recommended_actions[:6],
        "reasoningSummary": reasoning_summary,
    }
