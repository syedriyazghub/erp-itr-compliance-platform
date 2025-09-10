from src.models.base import MongoBase
from pydantic import Field
from datetime import datetime

class MigrationJob(MongoBase):
    tenant_id: str
    source: str = Field(..., description="Source system e.g. Odoo")
    target: str = Field(..., description="Target system e.g. ERPNext")
    status: str = Field(default="pending", description="Job status [pending/running/completed/failed]")
    started_at: datetime = Field(default_factory=datetime.utcnow)
    finished_at: datetime | None = None
    details: dict | None = None
