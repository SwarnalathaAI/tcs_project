# Project Report Summary — AI Root Cause & Decision Agent

## Project Title

**AI Root Cause & Decision Agent**

## Project Type

Mini Project 2 — Intelligent incident analysis and decision support

## Objective

Build an AI agent that studies logs, alerts, past incidents, and similar historical cases, then recommends the likely root cause.

## Real Example

Issue: “Website slow for customers.”

The agent checks CPU usage, delayed database response, and similar past incidents. The expected output is a likely root cause such as a database bottleneck.

## Team Will Learn

- Agent workflows
- Decision trees
- Retrieval Augmented Generation (RAG)
- Log analytics
- Reasoning systems

## Tools Used

- LangChain
- CrewAI
- FAISS
- Pandas
- Sample logs and alerts

## Team Must Focus On

- Explain RCA methodologies
- Create simulated enterprise scenarios
- Validate recommendations

## Deliverables

- RCA chatbot
- Incident similarity engine
- Top 3 probable causes report

## Feature Summary

### 1. Incident Analysis
- Analyze alerts, logs, and historical incidents
- Summarize the investigation in a structured way

### 2. Root Cause Prediction
- Show the top 3 probable causes
- Include confidence values and supporting evidence

### 3. Incident Similarity Search
- Find similar historical incidents
- Reuse previous resolutions as evidence

### 4. Log Analysis
- Inspect uploaded `.txt`, `.log`, and `.csv` files
- Highlight errors, warnings, and critical patterns

### 5. Decision Support
- Recommend likely causes and next actions
- Support manual validation by operators or students

### 6. RCA Chatbot
- Answer questions about incidents, logs, and root causes

## Sample Scenarios

| Scenario | Expected Hint |
|----------|---------------|
| Database Bottleneck | Slow query latency, connection saturation |
| High CPU Usage | Hot service process or traffic spike |
| Memory Leak | Growing memory footprint over time |
| Network Latency | Timeout or packet delay symptoms |
| API Failure | Upstream service or dependency outage |
| Service Crash | Process exit, exception, or restart loop |
| Disk Full | Storage exhaustion affecting writes |
| Authentication Failure | Invalid token, auth outage, or misconfiguration |

## Technology Stack

| Layer | Technology |
|-------|------------|
| Frontend | Next.js 15, React 18, TypeScript, Tailwind CSS |
| Backend | Python 3.12, Flask, Celery |
| AI / RAG | LangChain, CrewAI, FAISS |
| Data Handling | Pandas, PostgreSQL |
| Infrastructure | Docker Compose |

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/incidents/:id/root-cause-analysis` | Structured RCA output |
| GET | `/api/incidents/:id/similar` | Similar historical incidents |
| POST | `/api/log-analysis/analyze` | Analyze uploaded log file |
| POST | `/api/demo/seed` | Load demo incident data |

## Conclusion

The AI Root Cause & Decision Agent demonstrates how an AI system can reason over logs, alerts, and incident history to produce a ranked root-cause report and decision support output for incident response.
