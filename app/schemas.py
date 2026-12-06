from datetime import date, datetime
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

class TaskCreate(BaseModel):
    title: str
    due_date: date | None = None

class TaskRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    goal_id: int
    id: int
    title: str
    due_date: date | None
    done: bool 
    done_at: datetime | None
    created_at: datetime

class TaskUpdate(BaseModel):
    title: str | None = None
    due_date: date | None = None
    done: bool | None = None
