from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="Task Tracker API")


class TaskCreate(BaseModel):
    title: str
    description: str = ""
    completed: bool = False


tasks: dict[int, dict] = {}
next_task_id = 1


@app.get("/")
def home():
    return {"message": "Task Tracker API is running"}


@app.get("/health")
def health_check():
    return {"status": "healthy"}


@app.post("/tasks", status_code=201)
def create_task(task: TaskCreate):
    global next_task_id

    task_id = next_task_id
    tasks[task_id] = {
        "id": task_id,
        **task.model_dump(),
    }
    next_task_id += 1

    return tasks[task_id]


@app.get("/tasks")
def list_tasks():
    return list(tasks.values())


@app.get("/tasks/{task_id}")
def get_task(task_id: int):
    if task_id not in tasks:
        raise HTTPException(status_code=404, detail="Task not found")

    return tasks[task_id]