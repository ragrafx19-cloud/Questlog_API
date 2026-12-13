from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.models.character import Character
from app.models.item import Item
from app.models.inventory import Inventory
from app.schemas.inventory import InventoryResponse

router = APIRouter(
    prefix="/characters",
    tags=["Inventory"]
)


@router.post(
    "/{character_id}/inventory/{item_id}",
    response_model=InventoryResponse
)
def add_item_to_inventory(
    character_id: int,
    item_id: int,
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

    inventory_entry = Inventory(
        character_id=character.id,
        item_id=item.id
    )

    db.add(inventory_entry)
    db.commit()

    return {
        "message": f"{item.name} added to {character.name}"
    }


@router.get(
    "/{character_id}/inventory"
)
def get_inventory(
    character_id: int,
    db: Session = Depends(get_db)
):
    inventory_items = (
        db.query(Inventory)
        .filter(
            Inventory.character_id == character_id
        )
        .all()
    )

    return inventory_items


@router.post(
    "/{character_id}/equip/{item_id}"
)
def equip_item(
    character_id: int,
    item_id: int,
    db: Session = Depends(get_db)
):
    inventory_item = (
        db.query(Inventory)
        .filter(
            Inventory.character_id == character_id,
            Inventory.item_id == item_id
        )
        .first()
    )

    if not inventory_item:
        raise HTTPException(
            status_code=404,
            detail="Item not found in inventory"
        )

    inventory_item.equipped = True

    db.commit()

    return {
        "message": "Item equipped"
    }


@router.get(
    "/{character_id}/equipment"
)
def get_equipment(
    character_id: int,
    db: Session = Depends(get_db)
):
    equipped_items = (
        db.query(Inventory)
        .filter(
            Inventory.character_id == character_id,
            Inventory.equipped == True
        )
        .all()
    )

    items = []

    for inventory_item in equipped_items:
        item = (
            db.query(Item)
            .filter(
                Item.id == inventory_item.item_id
            )
            .first()
        )

        items.append(item)

    return items


@router.post(
    "/{character_id}/unequip/{item_id}"
)
def unequip_item(
    character_id: int,
    item_id: int,
    db: Session = Depends(get_db)
):
    inventory_item = (
        db.query(Inventory)
        .filter(
            Inventory.character_id == character_id,
            Inventory.item_id == item_id
        )
        .first()
    )

    if not inventory_item:
        raise HTTPException(
            status_code=404,
            detail="Item not found in inventory"
        )

    inventory_item.equipped = False

    db.commit()

    return {
        "message": "Item unequipped"
    }