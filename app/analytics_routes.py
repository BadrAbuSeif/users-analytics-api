"""Analytics endpoints."""

from fastapi import APIRouter

from app import analytics

router = APIRouter(prefix="/analytics", tags=["analytics"])


@router.get("/operations")
def operations():
    return analytics.operations_count()


@router.get("/activity-by-hour")
def activity_by_hour():
    return analytics.activity_by_hour()


@router.get("/users")
def users():
    return analytics.users_stats()


@router.get("/age-distribution")
def age_distribution():
    return analytics.age_distribution()
