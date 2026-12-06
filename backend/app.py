import json
from copy import deepcopy
from pathlib import Path
from threading import Lock
from typing import Annotated, Literal

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, ConfigDict, StringConstraints

from backend.summary import summarize_tasks
from backend.tasks import filter_tasks


TaskStatus = Literal["pending", "in_progress", "done"]
TaskTitle = Annotated[
    str,
    StringConstraints(strip_whitespace=True, min_length=1, max_length=200),
]
TASKS_PATH = Path(__file__).resolve().parent.parent / "data" / "tasks.json"


class Task(BaseModel):
    id: int
    title: str
    status: TaskStatus


class TaskSummary(BaseModel):
    pending: int
    in_progress: int
    done: int


class TaskCreate(BaseModel):
    model_config = ConfigDict(extra="forbid")
    title: TaskTitle


class TaskStatusUpdate(BaseModel):
    model_config = ConfigDict(extra="forbid")
    status: TaskStatus


def load_tasks():
    return json.loads(TASKS_PATH.read_text(encoding="utf-8"))


def create_app(initial_tasks=None):
    seed = load_tasks() if initial_tasks is None else initial_tasks
    tasks = deepcopy(seed)
    lock = Lock()
    application = FastAPI(title="workflow-trk1 API")

    @application.get("/health")
    def health():
        return {"status": "ok"}

    @application.get("/tasks", response_model=list[Task])
    def list_tasks(status: TaskStatus | None = None):
        with lock:
            return deepcopy(filter_tasks(tasks, status))

    @application.get("/summary", response_model=TaskSummary)
    def task_summary(status: TaskStatus | None = None):
        with lock:
            return summarize_tasks(filter_tasks(tasks, status))

    @application.post("/tasks", response_model=Task, status_code=201)
    def create_task(payload: TaskCreate):
        with lock:
            task_id = max((task["id"] for task in tasks), default=0) + 1
            task = {
                "id": task_id,
                "title": payload.title,
                "status": "pending",
            }
            tasks.append(task)
            return task.copy()

    @application.patch("/tasks/{task_id}", response_model=Task)
    def update_task_status(task_id: int, payload: TaskStatusUpdate):
        with lock:
            for task in tasks:
                if task["id"] == task_id:
                    task["status"] = payload.status
                    return task.copy()

        raise HTTPException(status_code=404, detail="Task not found")

    return application


app = create_app()