from loguru import logger

def get_logger(name: str = "app"):
    return logger.bind(name=name)
