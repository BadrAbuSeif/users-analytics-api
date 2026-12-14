"""Application entry point."""

from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from app.analytics_routes import router as analytics_router
from app.mongo import client, users_collection
from app.posts_routes import router as posts_router
from app.routes import router as users_router
from app.storage import UPLOAD_DIR


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Fail early if MongoDB is unreachable, and make sure emails stay unique.
    client.admin.command("ping")
    users_collection.create_index("email", unique=True)
    yield
    client.close()


app = FastAPI(title="Users Analytics API", version="1.0.0", lifespan=lifespan)

# StaticFiles needs the folder to exist before it is mounted.
UPLOAD_DIR.mkdir(exist_ok=True)
app.mount("/uploads", StaticFiles(directory=UPLOAD_DIR), name="uploads")

app.include_router(users_router)
app.include_router(posts_router)
app.include_router(analytics_router)
