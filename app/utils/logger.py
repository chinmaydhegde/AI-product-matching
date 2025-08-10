import logging
from pymongo import MongoClient
from app.config import config
from log4mongo.handlers import MongoHandler

def configure_logging():
    """Configure logging with MongoDB handler"""
    logger = logging.getLogger()
    logger.setLevel(logging.INFO)

    # MongoDB handler for system logs
    mongo_handler = MongoHandler(
        host=config.mongo_uri,
        database_name='sereact',
        collection=config.log_collection
    )
    
    formatter = logging.Formatter(
        '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )
    mongo_handler.setFormatter(formatter)
    
    logger.addHandler(mongo_handler)
