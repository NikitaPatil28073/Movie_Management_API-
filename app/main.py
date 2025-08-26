from fastapi import FastAPI
from app.config import settings
from app.models.db import init_db
from app.errors import register_exception_handlers
from app.routers.movies_router import router as movies_router

app = FastAPI(
    title=settings.app_name,
    version="1.0.0",
    description="A simple Movie Management API with CRUD, pagination, and Swagger docs.",
)

register_exception_handlers(app)
app.include_router(movies_router)

@app.on_event("startup")
def on_startup():
    init_db()
