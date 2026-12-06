from contextlib import asynccontextmanager
from typing import Annotated, Literal

from fastapi import Depends, FastAPI, HTTPException
from pydantic import BaseModel, ConfigDict, StringConstraints, field_validator
from sqlalchemy import func, select
from sqlalchemy.orm import Session

from backend.database import (
    create_database_engine,
    create_session_factory,
)
from backend.models import TaskRecord


TaskStatus = Literal["pending", "in_progress", "done"]
TaskTitle = Annotated[
    str,
    StringConstraints(strip_whitespace=True, min_length=1, max_length=200),
]


class Task(BaseModel):
    model_config = ConfigDict(from_attributes=True)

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

    @field_validator("title")
    @classmethod
    def reject_nul(cls, title: str) -> str:
        if "\x00" in title:
            raise ValueError("Title must not contain a NUL character")
        return title


class TaskStatusUpdate(BaseModel):
    model_config = ConfigDict(extra="forbid")
    status: TaskStatus


def create_app(session_factory=None):
    owned_engine = None

    if session_factory is None:
        owned_engine = create_database_engine()
        session_factory = create_session_factory(owned_engine)

    @asynccontextmanager
    async def lifespan(_application):
        try:
            yield
        finally:
            if owned_engine is not None:
                owned_engine.dispose()

    application = FastAPI(
        title="workflow-trk1 API",
        lifespan=lifespan,
    )

    def get_session():
        with session_factory() as session:
            yield session

    @application.get("/health")
    def health():
        return {"status": "ok"}

    @application.get("/tasks", response_model=list[Task])
    def list_tasks(
        status: TaskStatus | None = None,
        session: Session = Depends(get_session),
    ):
        statement = select(TaskRecord).order_by(TaskRecord.id)

        if status is not None:
            statement = statement.where(TaskRecord.status == status)

        return [
            Task.model_validate(record)
            for record in session.scalars(statement)
        ]

    @application.get("/summary", response_model=TaskSummary)
    def task_summary(
        status: TaskStatus | None = None,
        session: Session = Depends(get_session),
    ):
        statement = select(
            TaskRecord.status,
            func.count(),
        ).group_by(TaskRecord.status)

        if status is not None:
            statement = statement.where(TaskRecord.status == status)

        counts = {"pending": 0, "in_progress": 0, "done": 0}

        for task_status, count in session.execute(statement):
            counts[task_status] = count

        return counts

    @application.post("/tasks", response_model=Task, status_code=201)
    def create_task(
        payload: TaskCreate,
        session: Session = Depends(get_session),
    ):
        with session.begin():
            record = TaskRecord(title=payload.title)
            session.add(record)
            session.flush()
            result = Task.model_validate(record)

        return result

    @application.patch("/tasks/{task_id}", response_model=Task)
    def update_task_status(
        task_id: int,
        payload: TaskStatusUpdate,
        session: Session = Depends(get_session),
    ):
        with session.begin():
            record = session.get(TaskRecord, task_id)

            if record is None:
                raise HTTPException(
                    status_code=404,
                    detail="Task not found",
                )

            record.status = payload.status
            session.flush()
            result = Task.model_validate(record)

        return result

    return application
