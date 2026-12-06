from datetime import datetime

from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import select

from app.schemas import GoalCreate, GoalRead, GoalUpdate, TaskCreate, TaskRead, TaskUpdate 
from app.models import Goal, Task
from app.database import Base, engine, get_db

Base.metadata.create_all(bind=engine)

app = FastAPI(title="RemBot")


@app.get("/health")
async def health():
    return {"status": "ok"}

@app.post("/api/goals", response_model= GoalRead, status_code=201)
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

@app.post("/api/goals/{goal_id}/tasks", response_model=TaskRead, status_code=201)
def create_task(goal_id: int, task: TaskCreate, db: Session = Depends(get_db)):
    goal = db.get(Goal, goal_id)
    if goal is None:
        raise HTTPException(status_code=404, detail="Goal not found")
    new_task = Task(**task.model_dump(), goal_id=goal_id)
    db.add(new_task)
    db.commit()
    db.refresh(new_task)
    return new_task

@app.get("/api/goals/{goal_id}/tasks", response_model=list[TaskRead])
def get_tasks(goal_id: int, db: Session = Depends(get_db)):
    goal = db.get(Goal, goal_id)
    if goal is None:
        raise HTTPException(status_code=404, detail="Goal not found")
    return db.scalars(select(Task).where(Task.goal_id == goal_id)).all()

@app.get("/api/tasks/{task_id}", response_model= TaskRead)
def get_task(task_id: int, db: Session = Depends(get_db)):
    task = db.get(Task, task_id)
    if task is None:
        raise HTTPException(status_code=404, detail="Task not found")
    return task

@app.patch("/api/tasks/{task_id}", response_model= TaskRead)
def update_task(task_id: int, task_in: TaskUpdate, db: Session = Depends(get_db)):
    task = db.get(Task, task_id)
    if task is None:
        raise HTTPException(status_code=404, detail="Task not found")
    if task_in.done is not None:
        task.done = task_in.done
        if task_in.done == True:
            task.done_at = datetime.now
        else:
            task.done_at = None
    if task_in.due_date is not None:
        task.due_date = task_in.due_date
    if task_in.title is not None:
        task.title = task_in.title
    db.commit()
    db.refresh(task)
    return task

@app.delete("/api/tasks/{task_id}", response_model=TaskRead)
def delete_task(task_id: int, db: Session = Depends(get_db)):
    task = db.get(Task, task_id)
    if task is None:
        raise HTTPException(status_code=404, detail="Task not found")
    deleted_task = TaskRead.model_validate(task)
    db.delete(task)
    db.commit()
    return deleted_task