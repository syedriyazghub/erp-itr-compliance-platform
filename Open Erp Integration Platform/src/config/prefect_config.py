from prefect import get_client
from src.config.settings import settings

async def get_prefect_client():
    return await get_client(api=settings.prefect_api_url)
