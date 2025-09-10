from src.config.mongo_config import db

class ConfigManager:
    async def create_config(self, data: dict):
        result = await db.configs.insert_one(data)
        data["_id"] = result.inserted_id
        return data

    async def list_configs(self):
        return [doc async for doc in db.configs.find()]

    async def get_config(self, tenant_id: str):
        return await db.configs.find_one({"tenant_id": tenant_id})
