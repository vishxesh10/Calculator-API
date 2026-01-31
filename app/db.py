from sqlmodel import create_engine, SQLModel, Session
from sqlalchemy.orm import sessionmaker


DATABASE_URL = "sqlite:///./data/database.db"


engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


# helper dependency (if used with Depends)
def get_session():
    with Session(engine) as session:
        yield session


# create tables function
def init_db():
    SQLModel.metadata.create_all(bind=engine)


# call on import to ensure DB exists when app starts
init_db()