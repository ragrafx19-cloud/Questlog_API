from pydantic import BaseModel


class QuestCreate(BaseModel):
    title: str
    description: str
    xp_reward: int


class QuestResponse(BaseModel):
    id: int
    title: str
    description: str
    xp_reward: int
    active: bool

    class Config:
        from_attributes = True