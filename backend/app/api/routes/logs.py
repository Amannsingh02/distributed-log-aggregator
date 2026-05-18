from fastapi import APIRouter, HTTPException
from app.schemas.log import LogIngest, LogResponse
from datetime import datetime, timezone
import uuid

router = APIRouter()

# temporary in-memory store (we'll replace with DB in Step 3)
log_store: list[dict] = []

@router.post("/ingest", response_model=LogResponse, status_code=201)
async def ingest_log(payload: LogIngest):
    log_entry = {
        "id": str(uuid.uuid4()),
        "service_name": payload.service_name,
        "level": payload.level,
        "message": payload.message,
        "timestamp": payload.timestamp or datetime.now(timezone.utc),
        "trace_id": payload.trace_id,
        "metadata": payload.metadata or {},
    }
    log_store.append(log_entry)
    return log_entry

@router.get("/logs", response_model=list[LogResponse])
async def get_logs(service: str = None, level: str = None, limit: int = 100):
    results = log_store
    if service:
        results = [l for l in results if l["service_name"] == service]
    if level:
        results = [l for l in results if l["level"] == level.upper()]
    return results[-limit:]