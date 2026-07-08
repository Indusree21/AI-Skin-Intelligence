from app.database.database import Base, engine
from app.models.user import User
from fastapi import FastAPI
from app.models.skin_profile import SkinProfile
from app.api.auth import router as auth_router
from app.api.skin_profile import router as skin_profile_router
app = FastAPI(
    title="AI Skin Intelligence API",
    version="1.0.0"
)
print(Base.metadata.tables.keys())
Base.metadata.create_all(bind=engine)
Base.metadata.create_all(bind=engine)
app.include_router(auth_router, prefix="/api/auth", tags=["Authentication"])
app.include_router(
    skin_profile_router,
    prefix="/api/skin-profile",
    tags=["Skin Profile"]
)

@app.get("/")
def root():
    return {
        "message": "AI Skin Intelligence Backend is Running 🚀"
    }