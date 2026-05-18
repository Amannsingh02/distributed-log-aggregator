from pydantic import BaseModel, Field, model_validator
from datetime import datetime, timezone
from typing import Optional
from enum import Enum
from uuid import UUID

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
    id: UUID
    service_name: str
    level: LogLevel
    message: str
    timestamp: datetime
    trace_id: Optional[str]
    metadata: Optional[dict] = None

    model_config = {"from_attributes": True}  # lets Pydantic read SQLAlchemy objects directly

    @model_validator(mode="before")
    @classmethod
    def extract_metadata(cls, values):
        # maps log_metadata (db column) → metadata (API response field)
        if hasattr(values, "log_metadata"):
            values.__dict__["metadata"] = values.log_metadata
        return values