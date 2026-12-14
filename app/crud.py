"""Database operations for users. Every change is also written to the logs."""

from datetime import datetime, timezone

from pymongo.errors import DuplicateKeyError

from app import schemas
from app.mongo import logs_collection, users_collection
from app.utils import as_api_document, mongo_id_query


class EmailTakenError(Exception):
    """Raised when another user already has the same email."""


def write_log(action: str, user_id: str, details: dict | None = None) -> None:
    logs_collection.insert_one(
        {
            "action": action,
            "user_id": user_id,
            "details": details or {},
            "timestamp": datetime.now(timezone.utc),
        }
    )


def get_user(user_id: str) -> dict | None:
    return as_api_document(users_collection.find_one(mongo_id_query(user_id)))


def get_users(skip: int, limit: int) -> list[dict]:
    cursor = users_collection.find().sort("_id", 1).skip(skip).limit(limit)
    return [as_api_document(user) for user in cursor]


def create_user(user: schemas.UserCreate) -> dict:
    document = user.model_dump()
    # The unique index on email does the duplicate check for us.
    try:
        result = users_collection.insert_one(document)
    except DuplicateKeyError as error:
        raise EmailTakenError from error

    created = as_api_document(users_collection.find_one({"_id": result.inserted_id}))
    write_log("create", created["id"], {"name": created["name"], "email": created["email"]})
    return created


def update_user(user_id: str, user: schemas.UserUpdate) -> dict | None:
    changes = user.model_dump(exclude_unset=True)
    # name and email are required, so a null must not overwrite them.
    changes = {k: v for k, v in changes.items() if v is not None or k == "age"}
    query = mongo_id_query(user_id)

    modified = False
    if changes:
        try:
            modified = users_collection.update_one(query, {"$set": changes}).modified_count > 0
        except DuplicateKeyError as error:
            raise EmailTakenError from error

    updated = as_api_document(users_collection.find_one(query))
    if updated and modified:
        write_log("update", updated["id"], changes)
    return updated


def delete_user(user_id: str) -> bool:
    if not users_collection.delete_one(mongo_id_query(user_id)).deleted_count:
        return False
    write_log("delete", user_id)
    return True
