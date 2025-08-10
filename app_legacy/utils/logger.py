import logging

import structlog
from log4mongo.handlers import MongoHandler
from pymongo import MongoClient

from app.config import config


def configure_logging():
    """Configure structured JSON logging with correlation support"""
    structlog.configure(
        processors=[
            structlog.contextvars.merge_contextvars,
            structlog.processors.JSONRenderer(),
        ],
        context_class=dict,
        logger_factory=structlog.stdlib.LoggerFactory(),
    )

    logger = logging.getLogger()
    logger.setLevel(logging.INFO)

    # JSON formatter with correlation ID support
    formatter = logging.Formatter(
        '{"time": "%(asctime)s", "level": "%(levelname)s", "correlation_id": "%(correlation_id)s", "module": "%(name)s", "message": "%(message)s"}'
    )

    # MongoDB handler
    mongo_handler = MongoHandler(
        host=config.mongo_uri,
        database_name="sereact",
        collection=config.log_collection,
        capped=True,
        capped_max=10000,
    )
    mongo_handler.setFormatter(formatter)

    # Console handler for local development
    console_handler = logging.StreamHandler()
    console_handler.setFormatter(formatter)

    logger.addHandler(mongo_handler)
    logger.addHandler(console_handler)
