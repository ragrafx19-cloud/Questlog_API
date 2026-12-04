from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.models.item import Item
from app.schemas.item import (
    ItemCreate,
    ItemResponse,
)

router = APIRouter(
    prefix="/items",
    tags=["Items"]
)


@router.post(
    "/",
    response_model=ItemResponse
)
def create_item(
    item: ItemCreate,
    db: Session = Depends(get_db)
):
    new_item = Item(
        name=item.name,
        attack=item.attack,
        defense=item.defense,
        intelligence=item.intelligence
    )

    db.add(new_item)
    db.commit()
    db.refresh(new_item)

    return new_item

@router.get(
    "/",
    response_model=list[ItemResponse]
)
def get_items(
    db: Session = Depends(get_db)
):
    return db.query(Item).all()


@router.get(
    "/{item_id}",
    response_model=ItemResponse
)
def get_item(
    item_id: int,
    db: Session = Depends(get_db)
):
    item = (
        db.query(Item)
        .filter(Item.id == item_id)
        .first()
    )

    if not item:
        raise HTTPException(
            status_code=404,
            detail="Item not found"
        )

    return item