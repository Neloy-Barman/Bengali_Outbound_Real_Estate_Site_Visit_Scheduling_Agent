import logging
from typing import Any, Union, Optional

class SelectedFilter(logging.Filter):
    def filter(self, record):
        return record.levelno in (logging.DEBUG, logging.INFO)
    
def configure_logger(name: str, level: Optional[Union[int, str]] = None, filter: Optional[Any] = None):
    # Getting Logger name
    logger = logging.getLogger(name=name)
    # Setting Up logging level
    if level:
        logger.setLevel(level=level)
    else:
        logger.setLevel(level=logging.DEBUG)
    # Stream Handler
    handler = logging.StreamHandler()
    # Addition of Filter
    if filter:
        handler.addFilter(filter=filter)
    # Formatter
    formatter = logging.Formatter('%(asctime)s - %(levelname)s %(name)s - %(message)s')
    # Setting Up the Formatter
    handler.setFormatter(formatter)
    # Addition of Handler to Logger
    logger.addHandler(handler)
    # Important
    logger.propagate = False
    return logger

def setup_logging():
    configure_logger(name = 'livekit.agents', filter=SelectedFilter())
    configure_logger(name = 'root', level=logging.INFO)
    configure_logger(name = 'boto3.resources.factory', level=logging.INFO)
    configure_logger(name = 'boto3.resources.action', level=logging.INFO)
