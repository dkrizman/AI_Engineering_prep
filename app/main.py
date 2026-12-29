from fastapi import FastAPI
from app.routers import ask, documents

app = FastAPI()
app.include_router(ask.router)
app.include_router(documents.router)

