from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from sqlalchemy import select

from app.schemas import GoalCreate, GoalRead 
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