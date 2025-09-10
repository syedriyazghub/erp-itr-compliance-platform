from src.config.mongo_config import db
from src.models.transaction import Transaction

class MigrationService:
    async def list_transactions(self):
        return [Transaction(**doc) async for doc in db.transactions.find()]

    async def get_transaction(self, txn_id: str):
        return await db.transactions.find_one({"txn_id": txn_id})

    async def create_transaction(self, txn: Transaction):
        doc = txn.dict(by_alias=True, exclude_none=True)
        await db.transactions.insert_one(doc)
        return txn
