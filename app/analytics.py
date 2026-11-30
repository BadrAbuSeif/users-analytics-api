# app/analytics.py
# حسابات الداتا ساينس: بنقرأ سجل مونجو ومستخدمي MySQL ونحللهم

import numpy as np
import pandas as pd
from sqlalchemy.orm import Session

from app import models
from app.mongo import logs_collection


def load_logs() -> pd.DataFrame:
    # بنجيب كل السجلات من مونجو ونحولها لجدول pandas
    records = list(logs_collection.find({}, {"_id": 0}))
    return pd.DataFrame(records)


def operations_count() -> dict:
    # كام عملية من كل نوع: create / update / delete
    df = load_logs()
    if df.empty:
        return {}
    return df["action"].value_counts().to_dict()


def activity_by_hour() -> dict:
    # النشاط حسب ساعة اليوم (0 لـ 23)
    df = load_logs()
    if df.empty:
        return {}
    df["timestamp"] = pd.to_datetime(df["timestamp"])
    return df["timestamp"].dt.hour.value_counts().sort_index().to_dict()


def users_stats(db: Session) -> dict:
    # إحصائيات بسيطة على المستخدمين الموجودين في MySQL
    ages = [age for (age,) in db.query(models.User.age).all() if age is not None]
    if not ages:
        return {"total_users": db.query(models.User).count()}

    series = pd.Series(ages)
    return {
        "total_users": db.query(models.User).count(),
        "average_age": round(float(series.mean()), 1),
        "min_age": int(series.min()),
        "max_age": int(series.max()),
    }


def age_distribution(db: Session) -> dict:
    # توزيع الأعمار بـ NumPy: المتوسط والوسيط والانحراف المعياري والربعين
    ages = np.array([a for (a,) in db.query(models.User.age).all() if a is not None])
    if ages.size == 0:
        return {}

    # بنحول كل رقم بـ float عشان FastAPI مش بيحول أنواع NumPy لـ JSON
    return {
        "count": int(ages.size),
        "mean": round(float(ages.mean()), 1),
        "median": float(np.median(ages)),
        "std": round(float(ages.std()), 1),
        "p25": float(np.percentile(ages, 25)),
        "p75": float(np.percentile(ages, 75)),
    }