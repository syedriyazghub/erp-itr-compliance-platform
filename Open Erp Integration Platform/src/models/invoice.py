from src.models.base import MongoBase
from pydantic import Field
from datetime import datetime

class Invoice(MongoBase):
    tenant_id: str
    invoice_number: str = Field(..., description="Invoice unique number")
    customer_id: str = Field(..., description="Associated customer id")
    amount: float = Field(..., description="Total invoice amount")
    status: str = Field(default="draft", description="Invoice status [draft/paid/cancelled]")
    created_at: datetime = Field(default_factory=datetime.utcnow)
    due_date: datetime | None = None
