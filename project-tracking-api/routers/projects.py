from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session

from database import get_session
from models import Project, ProjectCreate, ProjectUpdate, Task, TaskCreate
from services import project_service, task_service

router = APIRouter(prefix="/projects", tags=["Projects"])


@router.post("", response_model=Project, status_code=201)
def create_project(project: ProjectCreate, session: Session = Depends(get_session)):
    return project_service.create_project(session, project)


@router.get("", response_model=list[Project])
def get_projects(session: Session = Depends(get_session)):
    return project_service.get_projects(session)


@router.get("/{project_id}", response_model=Project)
def get_project(project_id: int, session: Session = Depends(get_session)):
    project = project_service.get_project(session, project_id)
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")
    return project


@router.patch("/{project_id}", response_model=Project)
def update_project(
    project_id: int, project: ProjectUpdate, session: Session = Depends(get_session)
):
    db_project = project_service.get_project(session, project_id)
    if not db_project:
        raise HTTPException(status_code=404, detail="Project not found")
    return project_service.update_project(session, db_project, project)


@router.delete("/{project_id}")
def delete_project(project_id: int, session: Session = Depends(get_session)):
    project = project_service.get_project(session, project_id)
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")

    project_service.delete_project(session, project)
    return {"message": "Project deleted"}


@router.post("/{project_id}/tasks", response_model=Task, status_code=201)
def create_task(
    project_id: int, task: TaskCreate, session: Session = Depends(get_session)
):
    project = project_service.get_project(session, project_id)
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")
    return task_service.create_task(session, project_id, task)


@router.get("/{project_id}/tasks", response_model=list[Task])
def get_project_tasks(project_id: int, session: Session = Depends(get_session)):
    project = project_service.get_project(session, project_id)
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")
    return task_service.get_project_tasks(session, project_id)
