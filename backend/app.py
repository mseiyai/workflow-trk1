import json
from pathlib import Path
from typing import Literal

from fastapi import FastAPI
from pydantic import BaseModel

from backend.summary import summarize_tasks
from backend.tasks import filter_tasks


TaskStatus = Literal["pending", "in_progress", "done"]
TASKS_PATH = Path(__file__).resolve().parent.parent / "data" / "tasks.json"


class Task(BaseModel):
    id: int
    title: str
    status: TaskStatus


class TaskSummary(BaseModel):
    pending: int
    in_progress: int
    done: int


app = FastAPI(title="workflow-trk1 API")


def load_tasks():
    return json.loads(TASKS_PATH.read_text(encoding="utf-8"))


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/tasks", response_model=list[Task])
def list_tasks(status: TaskStatus | None = None):
    return filter_tasks(load_tasks(), status)


@app.get("/summary", response_model=TaskSummary)
def task_summary(status: TaskStatus | None = None):
    tasks = filter_tasks(load_tasks(), status)
    return summarize_tasks(tasks)
