from src.models.base import MongoBase
from pydantic import BaseModel, Field
from datetime import datetime

class Transaction(MongoBase):
    txn_id: str
    customer_id: str
    amount: float
    created_at: datetime = Field(default_factory=datetime.utcnow)
