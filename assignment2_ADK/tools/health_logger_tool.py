from loguru import logger
from typing import Dict, Any

class HealthLogger:
    def __init__(self, log_file: str):
        self.name = "Health Logger"
        self.description = "A custom tool for logging workflow events and monitoring progress."
        logger.add(log_file, rotation="1 MB", format="{time} {level} {message}")

    def log(self, event: str, data: Dict[str, Any] = None):
        if data:
            logger.info(f"{event} | Data: {data}")
        else:
            logger.info(event)
