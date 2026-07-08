from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship

from app.database.database import Base


class SkinProfile(Base):
    __tablename__ = "skin_profiles"

    id = Column(Integer, primary_key=True, index=True)

    user_id = Column(Integer, ForeignKey("users.id"))

    age = Column(Integer)

    gender = Column(String)

    skin_type = Column(String)

    skin_tone = Column(String)

    skin_concern = Column(String)

    allergies = Column(String)

    current_routine = Column(String)
    sleep_hours = Column(Integer)
    water_intake = Column(Integer)
    stress_level = Column(String)
    exercise = Column(String)
    diet_type = Column(String)

    user = relationship(
    "User",
    back_populates="skin_profile"
)