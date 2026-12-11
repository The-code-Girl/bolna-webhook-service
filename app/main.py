
from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.database import Base, engine
from app import models
from app.routes import webhooks, calls


@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(bind=engine)
    yield


app = FastAPI(
    title="Bolna Webhook Service",
    description="A reliable call status webhook processing service.",
    version="1.0.0",
    lifespan=lifespan
)

app.include_router(webhooks.router)
app.include_router(calls.router)


@app.get("/")
def home():
    return {"message": "Bolna Webhook Service is running!"}


@app.get("/health")
def health_check():
    return {"status": "healthy"}
