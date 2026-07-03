from fastapi import FastAPI
from app.database.database import engine

app = FastAPI(
    title="AI Skin Intelligence API",
    version="1.0.0"
)

@app.get("/")
def root():
    return {
        "message": "Backend Connected Successfully 🚀"
    }