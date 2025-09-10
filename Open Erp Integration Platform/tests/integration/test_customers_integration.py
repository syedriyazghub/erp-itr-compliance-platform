import pytest
from httpx import AsyncClient
from src.main import app
from src.models.customer import Customer

@pytest.mark.asyncio
async def test_customers_list(mock_customer_service, monkeypatch):
    from src.services import customer_service
    customer_service.CustomerService = mock_customer_service

    async with AsyncClient(app=app, base_url="http://test") as client:
        resp = await client.get("/api/v1/customers/")
        assert resp.status_code == 200
