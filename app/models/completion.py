from sqlalchemy import Column, Integer, ForeignKey
from sqlalchemy.orm import relationship

from app.core.database import Base


class Completion(Base):
    __tablename__ = "completions"

    id = Column(Integer, primary_key=True, index=True)

    character_id = Column(
        Integer,
        ForeignKey("characters.id")
    )

    quest_id = Column(
        Integer,
        ForeignKey("quests.id")
    )

    character = relationship("Character")
    quest = relationship("Quest")