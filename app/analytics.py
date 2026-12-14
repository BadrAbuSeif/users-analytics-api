"""Statistics built with Pandas and NumPy."""

import numpy as np
import pandas as pd

from app.mongo import logs_collection, users_collection


def load_logs() -> pd.DataFrame:
    records = list(logs_collection.find({}, {"_id": 0, "action": 1, "timestamp": 1}))
    return pd.DataFrame(records)


def load_ages() -> np.ndarray:
    """Ages of all users who have one."""
    users = users_collection.find({"age": {"$ne": None}}, {"age": 1})
    return np.array([user["age"] for user in users if "age" in user])


def operations_count() -> dict:
    """How many create / update / delete operations happened."""
    df = load_logs()
    if df.empty:
        return {}
    return df["action"].value_counts().to_dict()


def activity_by_hour() -> dict:
    """Number of operations per hour of the day (UTC)."""
    df = load_logs()
    if df.empty:
        return {}
    hours = pd.to_datetime(df["timestamp"]).dt.hour
    return hours.value_counts().sort_index().to_dict()


def users_stats() -> dict:
    total = users_collection.count_documents({})
    ages = load_ages()
    if ages.size == 0:
        return {"total_users": total}

    return {
        "total_users": total,
        "average_age": round(float(ages.mean()), 1),
        "min_age": int(ages.min()),
        "max_age": int(ages.max()),
    }


def age_distribution() -> dict:
    ages = load_ages()
    if ages.size == 0:
        return {}

    # p25 / p75: 25% and 75% of users are at or below these ages.
    return {
        "count": int(ages.size),
        "mean": round(float(ages.mean()), 1),
        "median": float(np.median(ages)),
        "std": round(float(ages.std()), 1),
        "p25": float(np.percentile(ages, 25)),
        "p75": float(np.percentile(ages, 75)),
    }
