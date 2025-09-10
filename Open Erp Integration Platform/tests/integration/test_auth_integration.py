import pytest
from httpx import AsyncClient
from src.main import app

@pytest.mark.asyncio
async def test_login_and_verify():
    async with AsyncClient(app=app, base_url="http://test") as client:
        resp = await client.post("/api/v1/auth/login", data={
            "username": "admin",
            "password": "admin"
        })
        assert resp.status_code == 200
        token = resp.json()["access_token"]

        verify_resp = await client.post("/api/v1/auth/verify", params={"token": token})
        assert verify_resp.json()["valid"] is True
