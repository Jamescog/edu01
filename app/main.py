from fastapi import FastAPI
from contextlib import asynccontextmanager
from app.database import init_db
from app.routes import users, progress


@asynccontextmanager
async def lifespan(app: FastAPI):
    await init_db()
    yield


app = FastAPI(
    title="Education Progress API",
    version="1.0.0",
    lifespan=lifespan
)

app.include_router(users.router)
app.include_router(progress.router)


@app.get("/")
async def root():
    return {"message": "Education Progress API"}
