import asyncio
from src.config.kafka_config import get_consumer
from src.logger import setup_logging

logger = setup_logging()

async def consume_odoo():
    consumer = await get_consumer(topic="odoo-events", group_id="odoo-consumer")
    try:
        async for msg in consumer:
            logger.info(f"Odoo Message Received: {msg.value.decode()}")
    finally:
        await consumer.stop()

if __name__ == "__main__":
    asyncio.run(consume_odoo())
