from typing import Callable
from contextlib import contextmanager
from fastapi import FastAPI
from loguru import logger
from pymongo import MongoClient
from core.config import (
    MONGODB_URL, MONGODB_MAX_CONNECTIONS_COUNT, MONGODB_MIN_CONNECTIONS_COUNT,
)


class MongoDB:
    """
    MongoDB class to hold a single MongoClient instance for the application.
    """
    client: MongoClient = None

mongo_db = MongoDB()

def mongodb_startup(app: FastAPI) -> None:
    """
    Establishes a connection to the MongoDB database on application startup.
    """
    logger.info('connect to the MongoDB...')
    mongo_client = MongoClient(
        MONGODB_URL,
        MaxPoolSize = MONGODB_MAX_CONNECTIONS_COUNT,
        MinPoolSize = MONGODB_MIN_CONNECTIONS_COUNT,
    )
    mongo_db.client = mongo_client
    app.state.mongo_client = mongo_client
    logger.info('MongoDB connection succeeded! ')

def mongodb_shutdown(app: FastAPI) -> None:
    """
    Closes the MongoDB connection on application shutdown.
    """
    logger.info('Closing the MongoDB connection...')
    app.state.mongo_client.close()
    logger.info('MondoDB connection closed! ')


def create_start_app_handler(app: FastAPI) -> Callable:
    """
    Creates an application startup handler that connects to MongoDB.
    """
    def start_app() -> None:
        mongodb_startup(app)
    return start_app

def create_stop_app_handler(app: FastAPI) -> Callable:
    """
    Creates an application shutdown handler that disconnects from MongoDB.
    """
    @logger.catch
    def stop_app() -> None:
        mongodb_shutdown(app)
    return stop_app

@contextmanager
def get_mongodb():
    """
    Context manager to get a temporary MongoDB client connection.
    """
    try:
        with MongoClient() as client:
            db = client["clean-database"]
            yield db
    except Exception as e:
        print(f'Error: {e}')
        raise