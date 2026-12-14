"""Database operations for posts."""

from app import schemas
from app.mongo import posts_collection
from app.utils import as_api_document, mongo_id_query


def create_post(post: schemas.PostCreate) -> dict:
    result = posts_collection.insert_one(post.model_dump())
    return as_api_document(posts_collection.find_one({"_id": result.inserted_id}))


def get_posts(skip: int, limit: int) -> list[dict]:
    # Newest posts first.
    cursor = posts_collection.find().sort("_id", -1).skip(skip).limit(limit)
    return [as_api_document(post) for post in cursor]


def get_post(post_id: str) -> dict | None:
    return as_api_document(posts_collection.find_one(mongo_id_query(post_id)))


def update_post(post_id: str, data: schemas.PostUpdate) -> dict | None:
    query = mongo_id_query(post_id)
    changes = data.model_dump(exclude_unset=True, exclude_none=True)
    if changes:
        posts_collection.update_one(query, {"$set": changes})
    return as_api_document(posts_collection.find_one(query))


def delete_post(post_id: str) -> dict | None:
    """Delete the post and return it, so the caller can remove its image."""
    return posts_collection.find_one_and_delete(mongo_id_query(post_id))
