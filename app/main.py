from fastapi import FastAPI

from app import models
from app.database import engine
from app.routes import router
from app.analytics_routes import router as analytics_router

models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Users API")
app.include_router(router)
app.include_router(analytics_router)