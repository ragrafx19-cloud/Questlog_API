from pydantic import BaseModel


class ItemCreate(BaseModel):
    name: str
    attack: int = 0
    defense: int = 0
    intelligence: int = 0


class ItemResponse(BaseModel):
    id: int
    name: str
    attack: int
    defense: int
    intelligence: int

    class Config:
        from_attributes = True