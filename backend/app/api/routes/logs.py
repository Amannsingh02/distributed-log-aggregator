from fastapi import APIRouter, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, desc
from app.core.database import get_db
from app.models.log import Log
from app.schemas.log import LogIngest, LogResponse
from datetime import datetime, timezone
import uuid

router = APIRouter()

@router.post("/ingest", response_model=LogResponse, status_code=201)
async def ingest_log(payload: LogIngest, db: AsyncSession = Depends(get_db)):
    log_entry = Log(
        id=uuid.uuid4(),
        service_name=payload.service_name,
        level=payload.level,
        message=payload.message,
        timestamp=payload.timestamp or datetime.now(timezone.utc),
        trace_id=payload.trace_id,
        log_metadata=payload.metadata or {},
    )
    db.add(log_entry)
    await db.flush()
    return log_entry

@router.get("/logs", response_model=list[LogResponse])
async def get_logs(
    db: AsyncSession = Depends(get_db),
    service: str = Query(None),
    level: str = Query(None),
    limit: int = Query(100, le=1000),
):
    query = select(Log).order_by(desc(Log.timestamp)).limit(limit)

    if service:
        query = query.where(Log.service_name == service)
    if level:
        query = query.where(Log.level == level.upper())

    result = await db.execute(query)
    return result.scalars().all()