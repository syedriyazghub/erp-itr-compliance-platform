from fastapi import APIRouter, HTTPException
from typing import List
from src.models.transaction import Transaction
from src.services.migration_service import MigrationService

router = APIRouter(prefix="/transactions")
migration_service = MigrationService()


@router.get("/", response_model=List[Transaction])
async def list_transactions():
    return await migration_service.list_transactions()


@router.get("/{txn_id}", response_model=Transaction)
async def get_transaction(txn_id: str):
    txn = await migration_service.get_transaction(txn_id)
    if not txn:
        raise HTTPException(status_code=404, detail="Transaction not found")
    return txn


@router.post("/", response_model=Transaction)
async def create_transaction(txn: Transaction):
    return await migration_service.create_transaction(txn)
