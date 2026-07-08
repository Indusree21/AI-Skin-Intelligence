from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database.database import get_db
from app.schemas.skin_profile import SkinProfileCreate, SkinProfileResponse
from app.services.skin_profile_service import (
    create_skin_profile,
    get_skin_profile,
    update_skin_profile
)

router = APIRouter()


@router.post("/", response_model=SkinProfileResponse)
def create_profile(profile: SkinProfileCreate, db: Session = Depends(get_db)):
    return create_skin_profile(db, profile)


@router.get("/{user_id}", response_model=SkinProfileResponse)
def get_profile(user_id: int, db: Session = Depends(get_db)):
    profile = get_skin_profile(db, user_id)

    if profile is None:
        raise HTTPException(
            status_code=404,
            detail="Skin profile not found"
        )

    return profile

@router.put("/{user_id}", response_model=SkinProfileResponse)
def update_profile(
    user_id: int,
    profile: SkinProfileCreate,
    db: Session = Depends(get_db)
):
    updated = update_skin_profile(db, user_id, profile)

    if updated is None:
        raise HTTPException(
            status_code=404,
            detail="Skin profile not found"
        )

    return updated

