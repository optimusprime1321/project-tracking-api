import os

from dotenv import load_dotenv
from sqlmodel import Session, create_engine

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")

engine = create_engine(DATABASE_URL)

# Diqqət: burada SQLModel.metadata.create_all() yoxdur!
# Cədvəlləri Alembic migration-ları yaradır və dəyişir.


def get_session():
    with Session(engine) as session:
        yield session
