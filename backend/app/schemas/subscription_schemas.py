from pydantic import BaseModel
from typing import Optional
from datetime import date

class SubscriptionCreateSchema(BaseModel):
    member_id: int
    plan_id: int

class SubscriptionResponseSchema(BaseModel):
    id: int
    member_id: int
    plan_id: int
    start_date: date
    end_date: Optional[date] = None
    remaining_entries: Optional[int] = None
    is_active: bool

    class Config:
        from_attributes = True