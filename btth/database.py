from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

Base = declarative_base()

DB_URL = "mysql+pymysql://root:12345678@localhost:3306/student_management_db"

engine = create_engine(DB_URL)

LocalSession = sessionmaker(
    bind=engine,
    expire_on_commit=False,
    autoflush=False,
    autocommit=False
)


def get_db():
    db = LocalSession()
    try:
        yield db
    finally:
        db.close()
    