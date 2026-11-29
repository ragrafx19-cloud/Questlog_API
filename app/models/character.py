from sqlalchemy import Column, Integer, String

from app.core.database import Base


class Character(Base):
    __tablename__ = "characters"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    level = Column(Integer, default=1)
    xp = Column(Integer, default=0)

    strength = Column(Integer, default=10)
    intelligence = Column(Integer, default=10)
    dexterity = Column(Integer, default=10)