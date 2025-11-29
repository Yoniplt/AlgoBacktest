from typing import Optional, List, Any
from uuid import UUID
from datetime import datetime
from pydantic import BaseModel, Json
from app.models.strategy import VisibilityType

# Shared properties
class StrategyBase(BaseModel):
    title: Optional[str] = None
    visibility: Optional[VisibilityType] = VisibilityType.private
    logic_graph: Optional[dict] = None # Accepts any JSON structure

# Properties to receive via API on creation
class StrategyCreate(StrategyBase):
    title: str
    logic_graph: dict

# Properties to receive via API on update
class StrategyUpdate(StrategyBase):
    pass

# Properties to return via API
class Strategy(StrategyBase):
    id: UUID
    user_id: UUID
    created_at: datetime

    class Config:
        from_attributes = True
