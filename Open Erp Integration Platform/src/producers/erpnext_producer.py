import asyncio
from src.config.kafka_config import get_producer

async def produce_erpnext(event: str):
    producer = await get_producer()
    try:
        await producer.send_and_wait("erpnext-events", value=event.encode())
    finally:
        await producer.stop()

if __name__ == "__main__":
    asyncio.run(produce_erpnext("New ERPNext Event"))
