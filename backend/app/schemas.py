# backend/app/schemas.py
from pydantic import BaseModel
from typing import Optional

class UserCreate(BaseModel):
    name: str
    shop_name: Optional[str] = None
    contact: Optional[str] = None

class InventoryBase(BaseModel):
    name: str
    brand: Optional[str] = None
    batch: Optional[str] = None
    quantity: int
    unit: Optional[str] = "units"
    notes: Optional[str] = None

class InventoryCreate(InventoryBase):
    pass

class InventoryOut(InventoryBase):
    id: int
    last_updated: Optional[str]
    class Config:
        orm_mode = True

class ChatQuery(BaseModel):
    message: str
