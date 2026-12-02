from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session

from database import get_session
from models import Task
from services import task_service

router = APIRouter(prefix="/tasks", tags=["Tasks"])


@router.patch("/{task_id}/done", response_model=Task)
def mark_task_done(task_id: int, session: Session = Depends(get_session)):
    task = task_service.get_task(session, task_id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    return task_service.mark_task_done(session, task)
