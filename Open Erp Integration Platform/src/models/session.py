from src.models.base import MongoBase
from pydantic import Field
from datetime import datetime

class Session(MongoBase):
    tenant_id: str
    user_id: str
    token: str
    created_at: datetime = Field(default_factory=datetime.utcnow)
    expires_at: datetime | None = None
    is_active: bool = True
