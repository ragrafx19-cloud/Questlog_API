from sqlalchemy import Column, Integer, ForeignKey, Boolean

from app.core.database import Base


class Inventory(Base):
    __tablename__ = "inventory"

    id = Column(Integer, primary_key=True, index=True)

    character_id = Column(
        Integer,
        ForeignKey("characters.id")
    )

    item_id = Column(
        Integer,
        ForeignKey("items.id")
    )

    equipped = Column(
        Boolean,
        default=False
    )