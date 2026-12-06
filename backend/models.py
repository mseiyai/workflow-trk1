from sqlalchemy import CheckConstraint, Identity, Integer, String, text
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column


class Base(DeclarativeBase):
    pass


class TaskRecord(Base):
    __tablename__ = "tasks"

    __table_args__ = (
        CheckConstraint(
            "title ~ '[^[:space:]]'",
            name="ck_tasks_title_not_blank",
        ),
        CheckConstraint(
            "status IN ('pending', 'in_progress', 'done')",
            name="ck_tasks_status",
        ),
    )

    id: Mapped[int] = mapped_column(
        Integer,
        Identity(),
        primary_key=True,
    )
    title: Mapped[str] = mapped_column(
        String(200),
        nullable=False,
    )
    status: Mapped[str] = mapped_column(
        String(20),
        nullable=False,
        server_default=text("'pending'"),
    )
