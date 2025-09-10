from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel
from typing import List
from src.services.config_manager import ConfigManager

router = APIRouter(prefix="/configs")
config_service = ConfigManager()


class ConfigCreate(BaseModel):
    tenant_id: str
    odoo_url: str | None = None
    odoo_api_key: str | None = None
    erpnext_url: str | None = None
    erpnext_api_key: str | None = None


class ConfigResponse(ConfigCreate):
    id: str


@router.post("/", response_model=ConfigResponse)
async def create_config(config: ConfigCreate):
    """
    Create new ERP tenant configuration.
    """
    try:
        return await config_service.create_config(config.dict())
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.get("/", response_model=List[ConfigResponse])
async def list_configs():
    """
    Return all tenant configurations.
    """
    return await config_service.list_configs()


@router.get("/{tenant_id}", response_model=ConfigResponse)
async def get_config(tenant_id: str):
    config = await config_service.get_config(tenant_id)
    if not config:
        raise HTTPException(status_code=404, detail="Tenant config not found")
    return config
