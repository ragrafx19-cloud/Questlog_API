from sqlalchemy import Column, Integer, String

from app.core.database import Base


class Item(Base):
    __tablename__ = "items"

    id = Column(Integer, primary_key=True, index=True)

    name = Column(String, nullable=False)

    attack = Column(Integer, default=0)
    defense = Column(Integer, default=0)
    intelligence = Column(Integer, default=0)