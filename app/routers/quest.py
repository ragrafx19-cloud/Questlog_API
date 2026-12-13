from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.models.quest import Quest
from app.schemas.quest import (
    QuestCreate,
    QuestResponse,
)

router = APIRouter(
    prefix="/quests",
    tags=["Quests"]
)


@router.post("/", response_model=QuestResponse)
def create_quest(
    quest: QuestCreate,
    db: Session = Depends(get_db)
    
):
    new_quest = Quest(
        title=quest.title,
        description=quest.description,
        xp_reward=quest.xp_reward,
        item_reward_id=quest.item_reward_id
    )

    db.add(new_quest)
    db.commit()
    db.refresh(new_quest)

    return new_quest


@router.get("/", response_model=list[QuestResponse])
def get_quests(
    db: Session = Depends(get_db)
):
    return db.query(Quest).all()