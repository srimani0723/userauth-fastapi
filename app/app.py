from fastapi import FastAPI
from contextlib import asynccontextmanager
from app.db import create_db_and_tables
from app import auth

@asynccontextmanager
async def lifespan(app: FastAPI):
    await create_db_and_tables()
    yield


app = FastAPI(lifespan=lifespan,title="FastAPI + Neon USERAUTH")

@app.get("/")
def read_root():
    return {"message":"FastAPI is running on Server..."}

app.include_router(auth.router,prefix="/auth",tags=["Auth"])

