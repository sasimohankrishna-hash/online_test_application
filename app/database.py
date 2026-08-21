from sqlmodel import create_engine, Session

DATABASE_URL = "postgresql+psycopg://postgres:Madhavi@localhost:5432/exam_hub_db"

engine = create_engine(
    DATABASE_URL,
    echo=True
)

def get_session():
    with Session(engine) as session:
        yield session
