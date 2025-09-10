import pytest
from httpx import AsyncClient
from src.main import app

@pytest.mark.asyncio
async def test_end_to_end():
    async with AsyncClient(app=app, base_url="http://test") as client:
        # 1. Health check
        health = await client.get("/api/v1/health/")
        assert health.status_code == 200
        assert health.json()["status"] == "ok"

        # 2. Login
        login = await client.post("/api/v1/auth/login", data={"username": "admin", "password": "admin"})
        assert login.status_code == 200
        token = login.json()["access_token"]

        # 3. Verify
        verify = await client.post("/api/v1/auth/verify", params={"token": token})
        assert verify.json()["valid"] is True
