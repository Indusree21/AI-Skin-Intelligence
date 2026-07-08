from pydantic import BaseModel


class SkinProfileCreate(BaseModel):
    user_id: int
    age: int
    gender: str
    skin_type: str
    skin_tone: str
    skin_concern: str
    allergies: str
    current_routine: str
    
    sleep_hours: int
    water_intake: int
    stress_level: str
    exercise: str
    diet_type: str
    

class SkinProfileResponse(SkinProfileCreate):
    id: int

    class Config:
        from_attributes = True