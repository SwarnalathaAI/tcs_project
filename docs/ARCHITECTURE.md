# Architecture — AI Root Cause & Decision Agent

## Overview

The system is organized around a simple RCA pipeline:

1. Collect incident text, logs, alerts, and past incident records
2. Retrieve similar cases with RAG and similarity search
3. Score possible causes using the decision agent
4. Return a ranked RCA report and chatbot response

The project is framed as a college mini project, so the documentation focuses on the decision-support workflow rather than the broader Aurora product surface.

## System Architecture

```mermaid
flowchart TB
    subgraph Input["Incident Inputs"]
        LOG[Logs]
        ALERT[Alerts]
        HIST[Past Incidents]
        DEMO[Sample Scenarios]
    end

    subgraph Retrieval["Retrieval Layer"]
        FAISS[FAISS Similarity Index]
        PANDAS[Pandas Preprocessing]
        RAG[RAG Context Builder]
    end

    subgraph Agent["Decision Layer"]
        RCA[RCA / Decision Agent]
        SCORE[Top 3 Cause Ranking]
        EXPLAIN[Evidence + Reasoning]
    end

    subgraph Output["Outputs"]
        CHAT[RCA Chatbot]
        REPORT[Incident Similarity Engine]
        PDF[Top 3 Probable Causes Report]
    end

    LOG --> PANDAS
    ALERT --> PANDAS
    HIST --> FAISS
    DEMO --> FAISS
    PANDAS --> RAG
    FAISS --> RAG
    RAG --> RCA
    RCA --> SCORE
    RCA --> EXPLAIN
    SCORE --> CHAT
    SCORE --> REPORT
    EXPLAIN --> PDF
```

## Core Modules

| Module | Location | Purpose |
|--------|----------|---------|
| Project Brief Docs | `README.md`, `docs/PROJECT_REPORT.md` | Mini-project scope and deliverables |
| Architecture Overview | `docs/ARCHITECTURE.md` | RCA workflow and module map |
| Homepage | `website/src/pages/index.tsx` | Public-facing project summary |
| Retrieval and ranking | application code | Similar incident lookup and probable-cause ranking |
| Demo data | application code | Sample incidents for presentation and validation |

## Feature Mapping

| Mini Project Requirement | Implementation |
|--------------------------|----------------|
| Explain RCA methodologies | Documentation and RCA reasoning output |
| Simulated enterprise scenarios | Demo incidents and sample logs/alerts |
| Validate recommendations | Evidence-based ranked causes and explanation text |
| Incident Similarity Engine | FAISS-backed similarity search |
| RCA Chatbot | Conversational incident Q&A |
| Top 3 Probable Causes Report | Structured RCA report output |

## Data Flow — Incident Analysis

1. A log, alert, or incident record is provided
2. Pandas prepares the text and incident fields for retrieval
3. FAISS finds similar incidents and historical context
4. The RAG layer combines current evidence with retrieved context
5. The decision agent ranks the top 3 likely causes
6. The system returns evidence, reasoning, and recommendations through the chatbot or report view

## Compatibility Note

The repository may still contain broader Aurora implementation files, but the documentation and presentation layer are now scoped to the AI Root Cause & Decision Agent mini project.
