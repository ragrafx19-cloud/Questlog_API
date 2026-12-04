from pydantic import BaseModel


class InventoryResponse(BaseModel):
    message: str