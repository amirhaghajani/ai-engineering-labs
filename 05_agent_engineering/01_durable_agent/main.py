from database import SessionLocal
from models import Task, TaskStep

with SessionLocal() as session:
    task = Task(
        name = "Test task",
    )

    session.add(task)
    session.flush()

    print(task.id)


with SessionLocal() as session2:
    task = session2.query(Task).filter_by(
        name="Test task"
    ).first()

    print(task)