from fastapi import APIRouter, HTTPException
from typing import List
from src.services.customer_service import CustomerService
from src.models.customer import Customer

router = APIRouter(prefix="/customers")
customer_service = CustomerService()


@router.get("/", response_model=List[Customer])
async def get_customers():
    return await customer_service.list_customers()


@router.get("/{customer_id}", response_model=Customer)
async def get_customer(customer_id: str):
    data = await customer_service.get_customer(customer_id)
    if not data:
        raise HTTPException(status_code=404, detail="Customer not found")
    return data


@router.post("/", response_model=Customer)
async def create_customer(customer: Customer):
    return await customer_service.create_customer(customer)


@router.put("/{customer_id}", response_model=Customer)
async def update_customer(customer_id: str, customer: Customer):
    updated = await customer_service.update_customer(customer_id, customer)
    if not updated:
        raise HTTPException(status_code=404, detail="Customer not found for update")
    return updated


@router.delete("/{customer_id}")
async def delete_customer(customer_id: str):
    deleted = await customer_service.delete_customer(customer_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Customer not found for delete")
    return {"status": "deleted", "id": customer_id}
