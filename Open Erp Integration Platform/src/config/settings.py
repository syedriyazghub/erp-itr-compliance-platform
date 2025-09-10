from pydantic import BaseSettings

class Settings(BaseSettings):
    # Mongo
    mongo_uri: str = "mongodb://localhost:27017"
    mongo_db: str = "erp_platform"

    # Kafka
    kafka_bootstrap_servers: str = "localhost:9092"
    kafka_topic_odoo: str = "odoo-events"
    kafka_topic_erpnext: str = "erpnext-events"

    # Prefect
    prefect_api_url: str = "http://localhost:4200/api"

    # Minio
    minio_endpoint: str = "localhost:9000"
    minio_access_key: str = "minioadmin"
    minio_secret_key: str = "minioadmin"
    minio_bucket: str = "erp-bucket"

    # JWT Auth
    jwt_secret: str = "supersecret"
    jwt_algorithm: str = "HS256"

    class Config:
        env_file = ".env"

settings = Settings()
