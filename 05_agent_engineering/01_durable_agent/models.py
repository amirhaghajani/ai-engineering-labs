from datetime import datetime, UTC
from sqlalchemy import (
    String,
    Integer,
    ForeignKey,
    DateTime,
    Text,
)
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship


class Base(DeclarativeBase):
    pass

class Task(Base):
    __tablename__ = "tasks"

    id: Mapped[int] = mapped_column(primary_key = True)
    name: Mapped[str] = mapped_column(String(200))
    status: Mapped[str] = mapped_column(String(30), default="pending")

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default = lambda: datetime.now(UTC)
    )

    started_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True),
        nullable = True
    )

    completed_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True),
        nullable = True
    )

    steps: Mapped[list["TaskStep"]] = relationship(
        back_populates= "task",
        cascade= "all, delete-orphan"
    )

class TaskStep(Base):
    __tablename__="task_steps"

    id: Mapped[int] = mapped_column(primary_key = True)

    task_id: Mapped[int] = mapped_column(
        ForeignKey("tasks.id"),
    )
    task: Mapped["Task"] = relationship(back_populates="steps")

    description: Mapped[str] = mapped_column(String(500))
    sequence: Mapped[int] = mapped_column(Integer)
    status: Mapped[str] = mapped_column(String(50), default="pending")

    result: Mapped[str | None] = mapped_column(Text, nullable = True)
    started_at: Mapped[datetime | None]= mapped_column(
        DateTime(timezone=True),
        nullable= True
    )

    completed_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True),
        nullable= True
    )