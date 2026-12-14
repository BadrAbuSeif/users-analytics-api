"""Small helpers shared by the database modules."""

from bson import ObjectId


def mongo_id_query(value: str) -> dict:
    """Build an `_id` filter from the ID in the URL.

    New documents use ObjectId. Some older ones were saved with integer IDs,
    so those are still supported.
    """
    if ObjectId.is_valid(value):
        return {"_id": ObjectId(value)}
    if value.isdecimal():
        return {"_id": int(value)}
    return {"_id": value}


def as_api_document(document: dict | None) -> dict | None:
    """Rename Mongo's `_id` to a string `id` before returning it."""
    if document is None:
        return None
    document["id"] = str(document.pop("_id"))
    return document
