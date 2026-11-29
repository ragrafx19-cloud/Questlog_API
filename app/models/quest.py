from sqlalchemy import Boolean, Column, Integer, String

from app.core.database import Base


class Quest(Base):
    __tablename__ = "quests"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    description = Column(String)
    xp_reward = Column(Integer, default=10)
    active = Column(Boolean, default=True)