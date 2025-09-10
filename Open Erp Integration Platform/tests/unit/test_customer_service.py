import pytest
from src.services.customer_service import CustomerService
from src.models.customer import Customer

@pytest.mark.asyncio
async def test_customer_crud(mocker):
    mocker.patch("src.config.mongo_config.db.customers.find", return_value=[])
    service = CustomerService()
    customers = await service.list_customers()
    assert customers == []
