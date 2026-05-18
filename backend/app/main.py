from fastapi import FastAPI
from app.api.routes.logs import router as logs_router
from app.core.database import engine, Base
from app.models.log import Log

async def lifespan(app):
    # runs on startup — creates tables if they don't exist
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield
    # runs on shutdown
    await engine.dispose()

app = FastAPI(
    title="Distributed Log Aggregator",
    description="Real-time log ingestion, search, and streaming",
    version="0.1.0",
    lifespan=lifespan,
)

app.include_router(logs_router, prefix="/api/v1", tags=["logs"])

@app.get("/health")
async def health():
    return {"status": "ok"}