from datetime import date

from sqlmodel import Field, SQLModel


class Project(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    name: str = Field(max_length=100)
    description: str | None = None
    # 2-ci migration: yeni sütun. None ola bilər, çünki köhnə layihələrdə bu məlumat yoxdur.
    deadline: date | None = None


# 3-cü migration: yeni cədvəl. Hər task bir layihəyə aiddir.
class Task(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    title: str = Field(max_length=200)
    is_done: bool = False
    project_id: int = Field(foreign_key="project.id")


# Aşağıdakı modellər cədvəl deyil (table=True yoxdur), ona görə migration yaratmır.
class ProjectCreate(SQLModel):
    name: str = Field(min_length=1, max_length=100)
    description: str | None = None
    deadline: date | None = None


class ProjectUpdate(SQLModel):
    name: str | None = Field(default=None, min_length=1, max_length=100)
    description: str | None = None
    deadline: date | None = None


class TaskCreate(SQLModel):
    title: str = Field(min_length=1, max_length=200)
