from src.models.base import MongoBase
from pydantic import Field
from datetime import datetime

class Document(MongoBase):
    tenant_id: str
    name: str = Field(..., description="Document name or identifier")
    file_url: str = Field(..., description="Path/URL of the file in MinIO")
    created_at: datetime = Field(default_factory=datetime.utcnow)
    metadata: dict | None = None
