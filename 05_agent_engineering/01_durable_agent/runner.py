from models import TaskStep, Task
from datetime import datetime, UTC
from sqlalchemy.orm import Session
from sqlalchemy import select
import time

def execute_step(session: Session, step: TaskStep):

    try:
    
        step.status = "running"
        step.started_at = datetime.now(UTC)
        session.commit()



        if step.sequence == 2:
            raise RuntimeError("Simulated crash")

        # pause for 2 seconds to simulate work being done
        time.sleep(2)

        step.status = "completed"
        step.completed_at = datetime.now(UTC)
        step.result = f"Completed: {step.description}"
        session.commit()

    except Exception:
        step.status = "failed"
        session.commit()
        raise


def run_task(session:Session, task_id: int):

    task = session.get(Task, task_id)
    if task is None:
        raise ValueError(f"Task {task_id} not found")

    if task.status=="completed":
        print(f"Task '{task.name}' is completed")
        return

    steps = session.scalars(
        select(TaskStep)
        .where(TaskStep.task_id == task_id)
        .order_by(TaskStep.sequence)
    ).all()

    if task.status!="running":
        task.started_at = datetime.now(UTC)
        task.status = "running"
        session.commit()

    for step in steps:
        if step.status == "completed":
            print(f"step '{step.description}' is completed, skippint it.")
            continue

        try:
            execute_step(session, step)
        except Exception as ex:
            print(f"step '{step.description}' throw error: {ex}")
            task.status = 'failed'
            session.commit()
            return

    task.status = "completed"
    task.completed_at = datetime.now(UTC)

    session.commit()