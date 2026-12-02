from sqlmodel import Session, select

from models import Project, ProjectCreate, ProjectUpdate, Task


def create_project(session: Session, project: ProjectCreate) -> Project:
    db_project = Project.model_validate(project)
    session.add(db_project)
    session.commit()
    session.refresh(db_project)
    return db_project


def get_projects(session: Session) -> list[Project]:
    return session.exec(select(Project)).all()


def get_project(session: Session, project_id: int) -> Project | None:
    return session.get(Project, project_id)


def update_project(
    session: Session, db_project: Project, project: ProjectUpdate
) -> Project:
    project_data = project.model_dump(exclude_unset=True)
    db_project.sqlmodel_update(project_data)

    session.add(db_project)
    session.commit()
    session.refresh(db_project)
    return db_project


def delete_project(session: Session, project: Project) -> None:
    # Əvvəlcə layihənin task-larını silirik, çünki onlar foreign key ilə layihəyə bağlıdır.
    tasks = session.exec(select(Task).where(Task.project_id == project.id)).all()
    for task in tasks:
        session.delete(task)
    # flush() task-ların silinməsini bazaya indi göndərir (commit hələ etmirik).
    session.flush()

    session.delete(project)
    session.commit()
