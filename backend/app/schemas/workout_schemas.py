

from pydantic import BaseModel, Field,validator
from typing import List, Optional
from datetime import datetime
class WorkoutLogCreateSchema(BaseModel):
    member_id: int
    exercise_name: str
    sets_done: int
    reps_done: int
    weight_used: float

    # ולידציה לערכים לא הגיוניים (לפי הדרישה בצילום)
    @validator('weight_used')
    def check_weight(cls, v):
        if v < 0:
            raise ValueError("Weight cannot be negative")
        return v

    @validator('sets_done', 'reps_done')
    def check_positive(cls, v):
        if v <= 0:
            raise ValueError("Sets and reps must be positive")
        return v

class WorkoutLogResponseSchema(BaseModel):
    id: int
    exercise_name: str
    sets_done: int
    reps_done: int
    weight_used: float
    performed_at: datetime

    class Config:
        from_attributes = True
# --- סכמה עבור תרגיל בודד ---
class WorkoutItemSchema(BaseModel):
    exercise_name: str = Field(..., min_length=2)
    sets: int = Field(..., gt=0)
    reps: str = Field(..., min_length=1)
    target_weight: Optional[float] = None
    notes: Optional[str] = None

    # התיקון: זה מה שחסר! מאפשר קריאה מאובייקט DB
    class Config:
        from_attributes = True

# --- סכמה עבור התוכנית כולה ---
class WorkoutPlanCreateSchema(BaseModel):
    member_id: int
    trainer_id: int
    title: str = Field(..., min_length=3)
    exercises: List[WorkoutItemSchema]

class WorkoutPlanResponseSchema(BaseModel):
    id: int
    title: str
    trainer_id: int
    is_active: bool
    exercises: List[WorkoutItemSchema]

    class Config:
        from_attributes = True