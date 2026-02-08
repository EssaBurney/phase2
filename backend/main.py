from fastapi import FastAPI, HTTPException
from sqlmodel import SQLModel, Session, create_engine, select
from pydantic import BaseModel
from typing import Optional

app = FastAPI(title="Todo Backend HF")

# Database setup
DATABASE_URL = "sqlite:///./todo.db"
engine = create_engine(DATABASE_URL, echo=True)

# Models
class Task(SQLModel, table=True):
    id: Optional[int] = None
    title: str
    description: Optional[str] = None
    completed: bool = False

SQLModel.metadata.create_all(engine)

# Pydantic model for creating tasks
class TaskCreate(BaseModel):
    title: str
    description: Optional[str] = None

# Routes
@app.get("/api/tasks")
def get_tasks():
    with Session(engine) as session:
        tasks = session.exec(select(Task)).all()
        return tasks

@app.get("/api/tasks/{task_id}")
def get_task(task_id: int):
    with Session(engine) as session:
        task = session.get(Task, task_id)
        if not task:
            raise HTTPException(status_code=404, detail="Task not found")
        return task

@app.post("/api/tasks")
def create_task(task: TaskCreate):
    with Session(engine) as session:
        new_task = Task.from_orm(task)
        session.add(new_task)
        session.commit()
        session.refresh(new_task)
        return new_task

@app.put("/api/tasks/{task_id}")
def update_task(task_id: int, task: TaskCreate):
    with Session(engine) as session:
        existing_task = session.get(Task, task_id)
        if not existing_task:
            raise HTTPException(status_code=404, detail="Task not found")
        existing_task.title = task.title
        existing_task.description = task.description
        session.add(existing_task)
        session.commit()
        session.refresh(existing_task)
        return existing_task

@app.patch("/api/tasks/{task_id}/complete")
def complete_task(task_id: int):
    with Session(engine) as session:
        task = session.get(Task, task_id)
        if not task:
            raise HTTPException(status_code=404, detail="Task not found")
        task.completed = True
        session.add(task)
        session.commit()
        session.refresh(task)
        return task

@app.delete("/api/tasks/{task_id}")
def delete_task(task_id: int):
    with Session(engine) as session:
        task = session.get(Task, task_id)
        if not task:
            raise HTTPException(status_code=404, detail="Task not found")
        session.delete(task)
        session.commit()
        return {"ok": True}
