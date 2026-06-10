# Installation Guide — AI Root Cause & Decision Agent

## Prerequisites

- Docker Desktop (recommended) or Docker + Docker Compose
- 8 GB+ RAM
- Git
- An LLM API key (OpenAI, Anthropic, Google, or Ollama)

## Quick Start (Docker)

```bash
# 1. Navigate to project root
cd aurora-main

# 2. Initialize environment
make init

# 3. Add your LLM API key to .env
#    Example: OPENAI_API_KEY=sk-...

# 4. Start all services
make dev
```

## Access URLs

| Service | URL |
|---------|-----|
| Frontend | http://localhost:3000 |
| Backend API | http://localhost:5080 |
| RCA Assistant (WebSocket) | ws://localhost:5006 |

## First-Time Setup

1. Open http://localhost:3000
2. Create an account and organization
3. Sign in to the dashboard
4. Click **Load Demo Incidents** on the Incident Analysis Dashboard
5. Open any incident to view structured root cause prediction
6. Use **Log Analysis** in the sidebar to upload sample log files
7. Open **RCA Assistant** to ask questions about incidents

## Demo Incidents Included

- Database Bottleneck
- High CPU Usage
- Memory Leak
- Network Latency
- API Failure
- Service Crash
- Disk Full
- Authentication Failure

## Manual Development Setup

### Backend

```bash
cd server
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
python main_compute.py
```

### Frontend

```bash
cd client
bun install   # or npm install
bun dev       # or npm run dev
```

## Environment Variables

Copy `.env.example` to `.env`. Key variables:

| Variable | Description |
|----------|-------------|
| `OPENAI_API_KEY` | LLM provider key |
| `POSTGRES_USER` | Database user (default: aurora) |
| `POSTGRES_DB` | Database name (default: aurora_db) |
| `FRONTEND_URL` | Frontend URL (default: http://localhost:3000) |
| `BACKEND_URL` | Backend URL for Next.js proxy |

## Troubleshooting

- **Backend not reachable**: Ensure Docker containers are running (`docker compose ps`)
- **No incidents visible**: Click "Load Demo Incidents" on the dashboard
- **RCA not generating**: Verify LLM API key in `.env` and restart services
- **Log upload fails**: Only `.txt`, `.log`, `.csv` files up to 5 MB are supported

## Stopping Services

```bash
make down
# or
docker compose down
```
