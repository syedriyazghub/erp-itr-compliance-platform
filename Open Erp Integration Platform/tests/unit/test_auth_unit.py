import pytest
from src.services.auth.auth_service import AuthService


@pytest.mark.asyncio
async def test_login_success():
    auth = AuthService()
    token = auth.login("admin", "admin")
    assert isinstance(token, str)


@pytest.mark.asyncio
async def test_login_failure():
    auth = AuthService()
    with pytest.raises(Exception):
        auth.login("wrong", "wrong")


@pytest.mark.asyncio
async def test_verify_valid():
    auth = AuthService()
    token = auth.login("admin", "admin")
    result = auth.verify_token(token)
    assert result["valid"] is True
    assert result["user"] == "admin"
