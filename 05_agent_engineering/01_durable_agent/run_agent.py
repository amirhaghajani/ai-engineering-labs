from database import SessionLocal
from runner import run_task

task_id = 4

with SessionLocal() as session:
    run_task(session, task_id)
