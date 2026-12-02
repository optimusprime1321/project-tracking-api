from fastapi import FastAPI

from routers import projects, tasks

# Burada create_all() çağırmırıq.
# Cədvəllər "alembic upgrade head" əmri ilə yaradılır.
app = FastAPI(title="Project Tracking API")

app.include_router(projects.router)
app.include_router(tasks.router)
