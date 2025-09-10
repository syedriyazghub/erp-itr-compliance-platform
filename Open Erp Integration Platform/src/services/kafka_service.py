import asyncio
from src.config.kafka_config import get_producer

class KafkaService:
    async def send_event(self, topic: str, key: str, message: str):
        producer = await get_producer()
        try:
            await producer.send_and_wait(topic, key=key.encode(), value=message.encode())
        finally:
            await producer.stop()
