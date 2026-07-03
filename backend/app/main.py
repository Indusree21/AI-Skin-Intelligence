from app.database.database import Base, engine
from app.models.user import User
from fastapi import FastAPI

from app.api.auth import router as auth_router

app = FastAPI(
    title="AI Skin Intelligence API",
    version="1.0.0"
)
Base.metadata.create_all(bind=engine)
app.include_router(auth_router, prefix="/api/auth", tags=["Authentication"])


@app.get("/")
def root():
    return {
        "message": "AI Skin Intelligence Backend is Running 🚀"
    }