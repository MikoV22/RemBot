from datetime import datetime
from typing import Literal

from pydantic import BaseModel, ConfigDict

class GoalCreate(BaseModel):
    category: Literal["Studies", "Projects", "Courses", "Sports"]
    name: str

class GoalRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    category: str
    name: str
    created_at: datetime

class GoalUpdate(BaseModel):
    category: Literal["Studies", "Projects", "Courses", "Sports"] | None = None
    name: str | None = None