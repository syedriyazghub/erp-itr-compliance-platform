from src.models.base import MongoBase
from pydantic import BaseModel

class Config(MongoBase):
    tenant_id: str
    odoo_url: str | None
    odoo_api_key: str | None
    erpnext_url: str | None
    erpnext_api_key: str | None
