from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import select

from app.schemas import GoalCreate, GoalRead, GoalUpdate 
from app.models import Goal, Task
from app.database import Base, engine, get_db

Base.metadata.create_all(bind=engine)

app = FastAPI(title="RemBot")


@app.get("/health")
async def health():
    return {"status": "ok"}

@app.post("/api/goals", response_model= GoalRead)
def create_goal(goal: GoalCreate, db: Session = Depends(get_db)):
    new_goal = Goal(**goal.model_dump())
    db.add(new_goal)
    db.commit()
    db.refresh(new_goal)
    return new_goal


@app.get("/api/goals", response_model = list[GoalRead])
def get_goals(db: Session = Depends(get_db)):
    return db.scalars(select(Goal)).all()

@app.get("/api/goals/{goal_id}", response_model= GoalRead)
def get_goal(goal_id: int, db: Session = Depends(get_db)):
    goal = db.get(Goal, goal_id)
    if goal is None:
        raise HTTPException(status_code=404, detail="Goal not found")
    return goal

@app.patch("/api/goals/{goal_id}", response_model= GoalRead)
def update_goal(goal_id: int, goal_in: GoalUpdate, db: Session = Depends(get_db)):
    goal = db.get(Goal, goal_id)
    if goal is None:
        raise HTTPException(status_code=404, detail="Goal not found")
    if goal_in.name is not None:
        goal.name = goal_in.name
    if goal_in.category is not None:
        goal.category = goal_in.category
    db.commit()
    db.refresh(goal)
    return goal

@app.delete("/api/goals/{goal_id}", response_model=GoalRead)
def delete_goal(goal_id: int, db: Session = Depends(get_db)):
    goal = db.get(Goal, goal_id)
    if goal is None:
        raise HTTPException(status_code=404, detail="Goal not found")
    deleted_goal = GoalRead.model_validate(goal)
    db.delete(goal)
    db.commit()
    return deleted_goal