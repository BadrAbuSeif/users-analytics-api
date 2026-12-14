"""Run the tests against an in-memory MongoDB, so no server is needed."""

import mongomock
import pymongo
import pytest

# Must happen before the app is imported.
pymongo.MongoClient = mongomock.MongoClient

from fastapi.testclient import TestClient  # noqa: E402

from app import mongo, storage  # noqa: E402
from app.main import app  # noqa: E402


@pytest.fixture
def client(tmp_path, monkeypatch):
    monkeypatch.setattr(storage, "UPLOAD_DIR", tmp_path)
    for collection in (mongo.users_collection, mongo.posts_collection, mongo.logs_collection):
        collection.drop()
    mongo.users_collection.create_index("email", unique=True)
    return TestClient(app)
