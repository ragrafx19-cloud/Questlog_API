from pydantic import BaseModel


class QuestCreate(BaseModel):
    title: str
    description: str
    xp_reward: int
    item_reward_id: int | None = None


class QuestResponse(BaseModel):
    id: int
    title: str
    description: str
    xp_reward: int
    active: bool
    item_reward_id: int | None = None

    class Config:
        from_attributes = True