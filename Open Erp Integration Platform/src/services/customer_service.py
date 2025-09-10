from src.config.mongo_config import db
from src.models.customer import Customer

class CustomerService:
    async def list_customers(self):
        return [Customer(**doc) async for doc in db.customers.find()]

    async def get_customer(self, customer_id: str):
        return await db.customers.find_one({"_id": customer_id})

    async def create_customer(self, customer: Customer):
        doc = customer.dict(by_alias=True, exclude_none=True)
        result = await db.customers.insert_one(doc)
        doc["_id"] = result.inserted_id
        return Customer(**doc)

    async def update_customer(self, customer_id: str, customer: Customer):
        update_doc = customer.dict(exclude_unset=True)
        result = await db.customers.update_one({"_id": customer_id}, {"$set": update_doc})
        if result.modified_count:
            return customer
        return None

    async def delete_customer(self, customer_id: str):
        result = await db.customers.delete_one({"_id": customer_id})
        return result.deleted_count > 0
