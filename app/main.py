from fastapi import FastAPI

from app import models
from app.database import Base, engine

Base.metadata.create_all(bind=engine)

app = FastAPI(title="RemBot")


@app.get("/health")
async def health():
    return {"status": "ok"}