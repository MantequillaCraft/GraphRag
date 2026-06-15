from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.api.routes import HealthRouter, KnowledgeBaseRouter, DocumentRouter
from app.core import settings
from app.services import GraphitiService


@asynccontextmanager
async def lifespan(app: FastAPI):
    if not GraphitiService.check_settings():
        raise RuntimeError("Check your .env file, something is missing")

    GraphitiService.initialize_client()
    await GraphitiService.build_indices()

    yield  # la app corre aquí


app = FastAPI(
    title=settings.app_name,
    version=settings.api_version,
    lifespan=lifespan,
)

app.include_router(HealthRouter)
app.include_router(KnowledgeBaseRouter)
app.include_router(DocumentRouter)
