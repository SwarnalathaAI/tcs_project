"""Demo incident seed data for the college mini project."""

from __future__ import annotations

from datetime import datetime, timedelta, timezone
from typing import Any


DEMO_INCIDENTS: list[dict[str, Any]] = [
    {
        "title": "Database Bottleneck — Slow Query Response",
        "service": "postgres-primary",
        "severity": "high",
        "source_type": "demo",
        "summary": """## Root Cause
- Connection pool exhaustion on the primary database node
- Long-running analytics queries blocking OLTP transactions

## Evidence
- `pg_stat_activity` shows 48/50 connections in use
- Average query latency increased from 12ms to 890ms
- Lock wait events spiked 340% in the last 15 minutes

## Recommendations
- Scale read replicas and route analytics workloads
- Add query timeout and connection pool limits
- Review and optimize top 5 slow queries""",
    },
    {
        "title": "High CPU Usage on API Gateway",
        "service": "api-gateway",
        "severity": "high",
        "source_type": "demo",
        "summary": """## Root Cause
- Traffic surge after marketing campaign launch
- Inefficient JWT validation loop consuming CPU cycles

## Evidence
- CPU utilization sustained at 94% across 6 pods
- Request rate increased 5x compared to baseline
- P95 latency degraded from 120ms to 2.1s

## Recommendations
- Enable horizontal pod autoscaling
- Cache JWT validation results with short TTL
- Add rate limiting on public endpoints""",
    },
    {
        "title": "Memory Leak in Order Processing Service",
        "service": "order-processor",
        "severity": "critical",
        "source_type": "demo",
        "summary": """## Root Cause
- Unclosed HTTP client connections in checkout workflow
- Heap growth correlates with failed payment retries

## Evidence
- Heap usage grew from 512MB to 3.8GB over 6 hours
- OOMKilled pod restarts every 45 minutes
- GC pause time increased to 4.2 seconds

## Recommendations
- Patch connection pooling in payment client module
- Add memory usage alerts at 75% threshold
- Deploy canary release with heap profiling enabled""",
    },
    {
        "title": "Network Latency Between Microservices",
        "service": "service-mesh",
        "severity": "medium",
        "source_type": "demo",
        "summary": """## Root Cause
- Cross-AZ traffic routing misconfiguration after deployment
- DNS resolution delays for internal service discovery

## Evidence
- Inter-service RTT increased from 2ms to 180ms
- 12% of requests routed through unintended availability zone
- CoreDNS query latency elevated to 85ms

## Recommendations
- Fix topology-aware routing rules in service mesh
- Pin critical services to same availability zone
- Tune DNS caching TTL for internal endpoints""",
    },
    {
        "title": "API Failure — Payment Provider Timeout",
        "service": "payment-api",
        "severity": "critical",
        "source_type": "demo",
        "summary": """## Root Cause
- External payment provider experiencing regional outage
- Missing circuit breaker caused cascading retry storms

## Evidence
- 38% of payment API calls returned HTTP 504
- Retry queue depth exceeded 12,000 messages
- Error budget consumed in 22 minutes

## Recommendations
- Enable circuit breaker with exponential backoff
- Fail over to secondary payment provider
- Display graceful degradation message to users""",
    },
    {
        "title": "Service Crash — Auth Worker Pod Restart Loop",
        "service": "auth-worker",
        "severity": "critical",
        "source_type": "demo",
        "summary": """## Root Cause
- Invalid configuration secret injected during last deploy
- Worker process exits on startup due to missing signing key

## Evidence
- CrashLoopBackOff on 4/4 auth-worker replicas
- Logs show `KeyError: JWT_SIGNING_KEY not found`
- Deployment revision rolled out 18 minutes ago

## Recommendations
- Roll back to previous stable deployment revision
- Validate secrets in CI/CD pre-deploy checks
- Add startup probe with configuration validation""",
    },
    {
        "title": "Disk Full on Log Aggregation Node",
        "service": "log-aggregator",
        "severity": "high",
        "source_type": "demo",
        "summary": """## Root Cause
- Log retention policy not enforced on index volumes
- Debug logging enabled globally after incident investigation

## Evidence
- `/var/log` partition at 98% capacity
- Ingestion rate increased 8x after debug flag change
- Write failures detected on 3 of 5 indexer nodes

## Recommendations
- Purge logs older than 14 days immediately
- Disable global debug logging
- Configure automated disk usage alerts at 80%""",
    },
    {
        "title": "Authentication Failure Spike",
        "service": "identity-service",
        "severity": "high",
        "source_type": "demo",
        "summary": """## Root Cause
- Clock skew between identity provider and application servers
- Expired SAML certificate rejected valid login assertions

## Evidence
- Login failure rate increased from 0.4% to 31%
- SAML assertion `NotOnOrAfter` validation errors in logs
- NTP drift detected on 3 application nodes (>120s)

## Recommendations
- Renew SAML signing certificate
- Enforce NTP synchronization across all nodes
- Add monitoring for authentication error rate anomalies""",
    },
]


def build_demo_rows(user_id: str, org_id: str | None) -> list[dict[str, Any]]:
    """Build insert-ready demo incident rows for a user."""
    now = datetime.now(timezone.utc)
    rows: list[dict[str, Any]] = []
    for idx, item in enumerate(DEMO_INCIDENTS):
        started_at = now - timedelta(hours=len(DEMO_INCIDENTS) - idx)
        rows.append(
            {
                "user_id": user_id,
                "org_id": org_id,
                "source_type": item["source_type"],
                "source_alert_id": 10_000 + idx,
                "status": "analyzed",
                "severity": item["severity"],
                "alert_title": item["title"],
                "alert_service": item["service"],
                "alert_environment": "demo",
                "aurora_status": "complete",
                "aurora_summary": item["summary"],
                "started_at": started_at,
                "analyzed_at": started_at + timedelta(minutes=8),
            }
        )
    return rows
