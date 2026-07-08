from sqlalchemy.orm import Session

from app.models.skin_profile import SkinProfile
from app.schemas.skin_profile import SkinProfileCreate
from app.models.skin_profile import SkinProfile

def create_skin_profile(db: Session, profile: SkinProfileCreate):
    new_profile = SkinProfile(
        user_id=profile.user_id,
        age=profile.age,
        gender=profile.gender,
        skin_type=profile.skin_type,
        skin_tone=profile.skin_tone,
        skin_concern=profile.skin_concern,
        allergies=profile.allergies,
        current_routine=profile.current_routine,
        sleep_hours=profile.sleep_hours,
        water_intake=profile.water_intake,
        stress_level=profile.stress_level,
        exercise=profile.exercise,
        diet_type=profile.diet_type
        
    )

    db.add(new_profile)
    db.commit()
    db.refresh(new_profile)

    return new_profile


def get_skin_profile(db: Session, user_id: int):
    return db.query(SkinProfile).filter(
        SkinProfile.user_id == user_id
    ).first()



def get_skin_profile(db, user_id):
    return db.query(SkinProfile).filter(
        SkinProfile.user_id == user_id
    ).first()

def update_skin_profile(db, user_id, profile):

    existing = db.query(SkinProfile).filter(
        SkinProfile.user_id == user_id
    ).first()

    if existing is None:
        return None

    existing.age = profile.age
    existing.gender = profile.gender
    existing.skin_type = profile.skin_type
    existing.skin_tone = profile.skin_tone
    existing.skin_concern = profile.skin_concern
    existing.allergies = profile.allergies
    existing.current_routine = profile.current_routine

    existing.sleep_hours = profile.sleep_hours
    existing.water_intake = profile.water_intake
    existing.stress_level = profile.stress_level
    existing.exercise = profile.exercise
    existing.diet_type = profile.diet_type

    db.commit()
    db.refresh(existing)

    return existing