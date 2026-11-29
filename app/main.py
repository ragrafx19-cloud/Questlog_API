from fastapi import FastAPI

from app.core.database import Base, engine

from app.models.character import Character
from app.models.quest import Quest
from app.models.completion import Completion

from app.routers import (
    character,
    quest,
    completion
)

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="QuestLog API"
)

app.include_router(character.router)
app.include_router(quest.router)
app.include_router(completion.router)
