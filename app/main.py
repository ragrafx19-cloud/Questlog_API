from fastapi import FastAPI

from app.core.database import Base, engine

from app.models.character import Character
from app.models.quest import Quest
from app.models.completion import Completion
from app.models.item import Item
from app.models.inventory import Inventory

from app.routers import (
    character,
    quest,
    completion,
    item,
    inventory
)

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="QuestLog API"
)

@app.get("/")
def root():
    return {
        "message": "Welcome to QuestLog API",
        "docs": "/docs"
    }

app.include_router(character.router)
app.include_router(quest.router)
app.include_router(completion.router)
app.include_router(item.router)
app.include_router(inventory.router)
