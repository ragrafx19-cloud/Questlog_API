from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.models.character import Character
from app.models.quest import Quest
from app.models.completion import Completion
from app.schemas import character, quest
from app.schemas.completion import CompletionResponse
from app.utils.calculations import calculate_level
from app.models.inventory import Inventory
from app.models.item import Item

router = APIRouter(
    prefix="/quests",
    tags=["Completions"]
)


@router.post(
    "/{quest_id}/complete/{character_id}",
    response_model=CompletionResponse
)
def complete_quest(
    quest_id: int,
    character_id: int,
    db: Session = Depends(get_db)
):
    character = (
        db.query(Character)
        .filter(Character.id == character_id)
        .first()
    )

    if not character:
        raise HTTPException(
            status_code=404,
            detail="Character not found"
        )

    quest = (
        db.query(Quest)
        .filter(Quest.id == quest_id)
        .first()
    )

    if not quest:
        raise HTTPException(
            status_code=404,
            detail="Quest not found"
        )

    completion = Completion(
        character_id=character.id,
        quest_id=quest.id
    )

    db.add(completion)

    character.xp += quest.xp_reward

    
    reward_item_name = None

    if quest.item_reward_id:
        reward_item = (
            db.query(Item)
            .filter(
                Item.id == quest.item_reward_id
            )
            .first()
        )

        if reward_item:
            inventory_entry = Inventory(
                character_id=character.id,
                item_id=reward_item.id
            )

            db.add(inventory_entry)

            reward_item_name = reward_item.name

    old_level = character.level

    character.level = calculate_level(
        character.xp
    )

    if character.level > old_level:
        character.strength += 1
        character.intelligence += 1
        character.dexterity += 1

    db.commit()

    return {
        "message": "Quest completed!",
        "xp_gained": quest.xp_reward,
        "total_xp": character.xp,
        "level": character.level,
        "item_reward": reward_item_name
    }