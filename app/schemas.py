from datetime import datetime
from typing import Literal

from pydantic import BaseModel, ConfigDict

class GoalCreate(BaseModel):
    name: Literal["Studies", "Projects", "Courses", "Sports"]
    category: str

class GoalRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    category: str
    created_at: datetime