from pydantic import BaseModel


class CompletionResponse(BaseModel):
    message: str
    xp_gained: int
    total_xp: int
    level: int
    item_reward: str | None = None