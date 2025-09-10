from src.models.base import MongoBase
from pydantic import BaseModel

class Customer(MongoBase):
    name: str
    email: str
    phone: str | None = None
