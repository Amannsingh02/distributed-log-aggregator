from fastapi import FastAPI
from app.api.routes.logs import router as logs_router

app = FastAPI(
    title="Distributed Log Aggregator",
    description="Real-time log ingestion, search, and streaming",
    version="0.1.0",
)

app.include_router(logs_router, prefix="/api/v1", tags=["logs"])

@app.get("/health")
async def health():
    return {"status": "ok"}