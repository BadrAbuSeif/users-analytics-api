"""MongoDB connection and the collections used across the app."""

import os

from pymongo import MongoClient

# The defaults match the service names in docker-compose.yml.
MONGO_URL = os.getenv("MONGO_URL", "mongodb://mongo:27017")
MONGO_DATABASE = os.getenv("MONGO_DATABASE", "app_logs")

client = MongoClient(MONGO_URL)
db = client[MONGO_DATABASE]

users_collection = db["users"]
posts_collection = db["posts"]
logs_collection = db["logs"]
