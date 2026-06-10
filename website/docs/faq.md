---
sidebar_position: 7
---

# FAQ

Frequently asked questions about the AI Root Cause & Decision Agent mini project.

## General

### What is Aurora?

The project is an AI agent that studies logs, alerts, and past incidents to recommend likely root causes and produce a structured RCA summary.

### Is Aurora open source?

The underlying codebase is based on Aurora and is licensed under Apache License 2.0.

### Do I need cloud provider accounts?

**No.** The mini project can be demonstrated with sample logs, alerts, and historical incidents. You only need an LLM API key to run the analysis workflow.

## Setup

### What are the system requirements?

- Docker and Docker Compose >= 28.x
- 8GB+ RAM recommended
- Any OS that runs Docker (macOS, Linux, Windows)

### How long does setup take?

About 5 minutes for basic setup. The quickstart guide walks you through:
1. Clone repository
2. Run `make init`
3. Add LLM API key
4. Run `make prod-prebuilt` (or `make prod-local` to build from source)

### Which LLM provider should I use?

We recommend **OpenRouter** because:
- Single API key for multiple models
- Pay-per-token (no monthly commitment)
- Easy to switch between models

### Can I run Aurora without Docker?

Docker is the supported deployment method. Running without Docker requires manually setting up all services (PostgreSQL, Redis, Vault, etc.).

## Features

### What can I ask Aurora?

Examples:
- "What is the likely root cause for this incident?"
- "Find similar incidents that match this log pattern"
- "Summarize the evidence behind the top 3 causes"
- "Analyze this log file for errors and anomalies"

### Which cloud providers are supported?

The mini project does not require live cloud providers for demonstration.

### Which observability tools are supported?

Sample logs and incidents are enough for the project brief.

### Can I use Aurora with Kubernetes?

The full Aurora codebase includes additional integrations, but they are not required for the mini-project RCA flow.

## Security

### Where are my credentials stored?

In the broader Aurora codebase, credentials use Vault. The mini-project presentation focuses on RCA output and sample data.

### Is my data sent to external services?

Only the analysis path you run is used; the mini-project does not require telemetry or additional cloud services.

### Can I self-host everything?

Yes, the project can be run locally with Docker and a compatible LLM provider.

## Development

### How do I contribute?

See the [Contributing Guide](https://github.com/arvo-ai/aurora/blob/main/CONTRIBUTING.md). The basic flow:
1. Fork the repository
2. Create a feature branch
3. Make changes
4. Submit a pull request

### Where do I report bugs?

Open an issue at [github.com/arvo-ai/aurora/issues](https://github.com/arvo-ai/aurora/issues) with:
- Clear description
- Steps to reproduce
- Error logs
- Environment details

### How do I request features?

Open an issue with the `enhancement` label describing:
- Use case
- Proposed solution
- Alternatives considered

## Troubleshooting

### Aurora won't start

See the [Troubleshooting Guide](/docs/troubleshooting). Common causes:
- Missing `.env` file (run `make init`)
- Port conflicts
- Docker not running

### "Vault token not set"

After first startup, you need to extract the root token:
```bash
docker logs vault-init 2>&1 | grep "Root Token:"
```
Add it to `.env` as `VAULT_TOKEN` and restart.

### Investigations are slow

LLM latency depends on:
- Model choice (GPT-4 is slower than GPT-3.5)
- Query complexity
- Provider load

Try using faster models for simple queries.

## Pricing

### Is Aurora free?

Aurora itself is free and open source. You'll pay for:
- **LLM API usage** - Based on tokens processed
- **Cloud provider costs** - If using cloud connectors
- **Infrastructure** - If deploying to cloud (optional)

### How much does the LLM cost?

Depends on usage. Rough estimates:
- Simple query: $0.01-0.05
- Full investigation: $0.10-0.50
- Complex RCA: $0.50-2.00

OpenRouter shows per-request costs for transparency.
