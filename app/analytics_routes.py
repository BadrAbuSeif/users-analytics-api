# app/analytics_routes.py

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app import analytics
from app.database import get_db

router = APIRouter(prefix="/analytics", tags=["analytics"])


@router.get("/operations")
def operations():
    return analytics.operations_count()


@router.get("/activity-by-hour")
def activity_by_hour():
    return analytics.activity_by_hour()


@router.get("/users")
def users(db: Session = Depends(get_db)):
    return analytics.users_stats(db)


@router.get("/age-distribution")
def age_distribution(db: Session = Depends(get_db)):
    return analytics.age_distribution(db)