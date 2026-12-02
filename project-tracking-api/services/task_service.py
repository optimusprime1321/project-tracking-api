from sqlmodel import Session, select

from models import Task, TaskCreate


def create_task(session: Session, project_id: int, task: TaskCreate) -> Task:
    db_task = Task(title=task.title, project_id=project_id)
    session.add(db_task)
    session.commit()
    session.refresh(db_task)
    return db_task


def get_project_tasks(session: Session, project_id: int) -> list[Task]:
    return session.exec(select(Task).where(Task.project_id == project_id)).all()


def get_task(session: Session, task_id: int) -> Task | None:
    return session.get(Task, task_id)


def mark_task_done(session: Session, task: Task) -> Task:
    task.is_done = True
    session.add(task)
    session.commit()
    session.refresh(task)
    return task
