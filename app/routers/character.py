from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.models.character import Character
from app.schemas.character import (
    CharacterCreate,
    CharacterResponse,
)

router = APIRouter(
    prefix="/characters",
    tags=["Characters"]
)


@router.post("/", response_model=CharacterResponse)
def create_character(
    character: CharacterCreate,
    db: Session = Depends(get_db)
):
    new_character = Character(
        name=character.name
    )

    db.add(new_character)
    db.commit()
    db.refresh(new_character)

    return new_character


@router.get("/", response_model=list[CharacterResponse])
def get_characters(
    db: Session = Depends(get_db)
):
    return db.query(Character).all()

@router.get(
    "/{character_id}",
    response_model=CharacterResponse
)
def get_character(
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

    return character
