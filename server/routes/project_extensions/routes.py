"""College project extensions: structured RCA, similar incidents, log analysis, demo data."""

from __future__ import annotations

import logging
import re
from difflib import SequenceMatcher
from uuid import UUID

from flask import Blueprint, jsonify, request

from services.demo_data import build_demo_rows
from services.log_analyzer import analyze_log_content
from services.rca_analyzer import build_structured_rca
from utils.auth.rbac_decorators import require_permission
from utils.auth.stateless_auth import get_org_id_from_request, set_rls_context
from utils.db.connection_pool import db_pool
from utils.log_sanitizer import sanitize

logger = logging.getLogger(__name__)

project_extensions_bp = Blueprint("project_extensions", __name__)

ALLOWED_LOG_EXTENSIONS = {".txt", ".log", ".csv"}
MAX_LOG_BYTES = 5 * 1024 * 1024


def _validate_uuid(value: str) -> bool:
    try:
        UUID(value)
        return True
    except (ValueError, TypeError):
        return False


def _similarity_score(a: str, b: str) -> float:
    if not a or not b:
        return 0.0
    return SequenceMatcher(None, a.lower(), b.lower()).ratio()


@project_extensions_bp.route("/api/incidents/<incident_id>/root-cause-analysis", methods=["GET"])
@require_permission("incidents", "read")
def get_root_cause_analysis(user_id, incident_id: str):
    if not _validate_uuid(incident_id):
        return jsonify({"error": "Invalid incident ID format"}), 400

    try:
        with db_pool.get_admin_connection() as conn:
            with conn.cursor() as cursor:
                set_rls_context(cursor, conn, user_id, log_prefix="[RCAAnalysis]")
                cursor.execute(
                    """
                    SELECT aurora_summary
                    FROM incidents
                    WHERE id = %s AND user_id = %s
                    """,
                    (incident_id, user_id),
                )
                row = cursor.fetchone()
                if not row:
                    return jsonify({"error": "Incident not found"}), 404
                summary = row[0]

                cursor.execute(
                    """
                    SELECT title, description, type, risk, command
                    FROM incident_suggestions
                    WHERE incident_id = %s
                    ORDER BY created_at ASC
                    """,
                    (incident_id,),
                )
                suggestions = [
                    {
                        "title": s[0],
                        "description": s[1],
                        "type": s[2],
                        "risk": s[3],
                        "command": s[4],
                    }
                    for s in cursor.fetchall()
                ]

        return jsonify(build_structured_rca(summary, suggestions)), 200
    except Exception:
        logger.exception("[RCAAnalysis] Failed for incident %s", sanitize(incident_id))
        return jsonify({"error": "Failed to build root cause analysis"}), 500


@project_extensions_bp.route("/api/incidents/<incident_id>/similar", methods=["GET"])
@require_permission("incidents", "read")
def get_similar_incidents(user_id, incident_id: str):
    if not _validate_uuid(incident_id):
        return jsonify({"error": "Invalid incident ID format"}), 400

    try:
        with db_pool.get_admin_connection() as conn:
            with conn.cursor() as cursor:
                set_rls_context(cursor, conn, user_id, log_prefix="[SimilarIncidents]")
                cursor.execute(
                    """
                    SELECT alert_title, alert_service, aurora_summary
                    FROM incidents
                    WHERE id = %s AND user_id = %s
                    """,
                    (incident_id, user_id),
                )
                current = cursor.fetchone()
                if not current:
                    return jsonify({"error": "Incident not found"}), 404

                title, service, summary = current
                cursor.execute(
                    """
                    SELECT id, alert_title, alert_service, aurora_summary, status, severity, analyzed_at
                    FROM incidents
                    WHERE user_id = %s
                      AND id <> %s
                      AND aurora_status = 'complete'
                      AND aurora_summary IS NOT NULL
                    ORDER BY analyzed_at DESC NULLS LAST, started_at DESC
                    LIMIT 50
                    """,
                    (user_id, incident_id),
                )
                candidates = cursor.fetchall()

        base_text = f"{title or ''} {service or ''} {summary or ''}"
        results = []
        for row in candidates:
            inc_id, inc_title, inc_service, inc_summary, status, severity, analyzed_at = row
            candidate_text = f"{inc_title or ''} {inc_service or ''} {inc_summary or ''}"
            score = _similarity_score(base_text, candidate_text)
            if inc_service and service and inc_service.lower() == service.lower():
                score = min(0.99, score + 0.15)
            if score < 0.2:
                continue

            resolution = ""
            if inc_summary:
                match = re.search(
                    r"(?:recommendation|remediation|resolution|fix)[^\n]*\n([\s\S]{0,300})",
                    inc_summary,
                    flags=re.IGNORECASE,
                )
                resolution = (match.group(1).strip() if match else inc_summary[:240]).strip()

            root_cause = ""
            if inc_summary:
                match = re.search(
                    r"(?:root cause|probable cause)[^\n]*\n([\s\S]*?)(?=\n#|\Z)",
                    inc_summary,
                    flags=re.IGNORECASE,
                )
                root_cause = (match.group(1).strip() if match else "").strip()
                root_cause = re.sub(r"^[-*•]\s+", "", root_cause.splitlines()[0] if root_cause else "")

            results.append(
                {
                    "id": str(inc_id),
                    "title": inc_title,
                    "service": inc_service,
                    "severity": severity,
                    "status": status,
                    "similarityPercent": round(score * 100, 1),
                    "previousResolution": resolution,
                    "historicalRootCause": root_cause or "See incident summary",
                    "analyzedAt": analyzed_at.isoformat() if analyzed_at else None,
                }
            )

        results.sort(key=lambda item: item["similarityPercent"], reverse=True)
        return jsonify({"similarIncidents": results[:5]}), 200
    except Exception:
        logger.exception("[SimilarIncidents] Failed for incident %s", sanitize(incident_id))
        return jsonify({"error": "Failed to retrieve similar incidents"}), 500


@project_extensions_bp.route("/api/log-analysis/analyze", methods=["POST"])
@require_permission("incidents", "read")
def analyze_log_file(user_id):
    del user_id  # auth enforced by decorator
    if "file" not in request.files:
        return jsonify({"error": "No file uploaded. Use multipart field 'file'."}), 400

    upload = request.files["file"]
    filename = upload.filename or "upload.log"
    extension = "." + filename.rsplit(".", 1)[-1].lower() if "." in filename else ""
    if extension not in ALLOWED_LOG_EXTENSIONS:
        return jsonify({"error": "Unsupported file type. Allowed: .txt, .log, .csv"}), 400

    raw = upload.read(MAX_LOG_BYTES + 1)
    if len(raw) > MAX_LOG_BYTES:
        return jsonify({"error": "File too large (max 5 MB)"}), 400

    try:
        content = raw.decode("utf-8")
    except UnicodeDecodeError:
        content = raw.decode("latin-1", errors="replace")

    return jsonify(analyze_log_content(content, filename)), 200


@project_extensions_bp.route("/api/demo/seed", methods=["POST"])
@require_permission("incidents", "write")
def seed_demo_incidents(user_id):
    org_id = get_org_id_from_request()
    rows = build_demo_rows(user_id, org_id)
    inserted = 0

    try:
        with db_pool.get_admin_connection() as conn:
            with conn.cursor() as cursor:
                set_rls_context(cursor, conn, user_id, log_prefix="[DemoSeed]")
                for row in rows:
                    cursor.execute(
                        """
                        INSERT INTO incidents (
                            user_id, org_id, source_type, source_alert_id, status, severity,
                            alert_title, alert_service, alert_environment,
                            aurora_status, aurora_summary, started_at, analyzed_at
                        )
                        VALUES (
                            %(user_id)s, %(org_id)s, %(source_type)s, %(source_alert_id)s,
                            %(status)s, %(severity)s, %(alert_title)s, %(alert_service)s,
                            %(alert_environment)s, %(aurora_status)s, %(aurora_summary)s,
                            %(started_at)s, %(analyzed_at)s
                        )
                        ON CONFLICT (org_id, source_type, source_alert_id, user_id) DO NOTHING
                        """,
                        row,
                    )
                    if cursor.rowcount:
                        inserted += 1
                conn.commit()

        return jsonify({"inserted": inserted, "total": len(rows)}), 200
    except Exception:
        logger.exception("[DemoSeed] Failed for user %s", sanitize(user_id))
        return jsonify({"error": "Failed to seed demo incidents"}), 500
