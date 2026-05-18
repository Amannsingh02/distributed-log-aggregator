# Distributed Log Aggregator

A production-grade distributed log aggregation system built with **FastAPI**, **PostgreSQL**, **Redis Streams**, and a real-time **React** dashboard.

## Architecture
- **Ingestor** — FastAPI REST + WebSocket API for log ingestion
- **Queue** — Redis Streams for decoupled, high-throughput ingestion
- **Storage** — PostgreSQL (structured metadata) + Elasticsearch (full-text search)
- **Dashboard** — React UI with real-time log streaming

## Tech Stack
| Layer | Technology |
|---|---|
| API | FastAPI + Uvicorn |
| Queue | Redis Streams |
| Database | PostgreSQL (asyncpg) |
| Search | Elasticsearch |
| Frontend | React + Tailwind |
| Infra | Docker Compose → Render / Railway |

## Getting Started
\`\`\`bash
# 1. Clone the repo
git clone https://github.com/Amannsingh02/distributed-log-aggregator.git

# 2. Start infrastructure
docker compose -f infra/docker/docker-compose.yml up -d

# 3. Install backend deps
cd backend && pip install -r requirements.txt

# 4. Run the API
uvicorn app.main:app --reload
\`\`\`

## Status
🚧 In active development — built as a portfolio project.