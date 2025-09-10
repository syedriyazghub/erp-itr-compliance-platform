from src.config.minio_config import minio_client
from src.config.settings import settings

class MinioService:
    def upload(self, file_name: str, file_path: str):
        minio_client.fput_object(settings.minio_bucket, file_name, file_path)

    def download(self, file_name: str, file_path: str):
        minio_client.fget_object(settings.minio_bucket, file_name, file_path)
