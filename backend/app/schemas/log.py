from pydantic import BaseModel, Field
from datetime import datetime, timezone
from typing import Optional
from enum import Enum
import uuid

class LogLevel(str, Enum):
    DEBUG = "DEBUG"
    INFO = "INFO"
    WARNING = "WARNING"
    ERROR = "ERROR"
    CRITICAL = "CRITICAL"

class LogIngest(BaseModel):
    service_name: str = Field(..., min_length=1, max_length=100, examples=["auth-service"])
    level: LogLevel
    message: str = Field(..., min_length=1, max_length=5000)
    timestamp: Optional[datetime] = Field(default_factory=lambda: datetime.now(timezone.utc))
    trace_id: Optional[str] = Field(default=None, examples=["abc-123-xyz"])
    metadata: Optional[dict] = Field(default={})

class LogResponse(BaseModel):
    id: str
    service_name: str
    level: LogLevel
    message: str
    timestamp: datetime
    trace_id: Optional[str]
    metadata: Optional[dict]