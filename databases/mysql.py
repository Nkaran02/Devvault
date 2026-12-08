from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker, declarative_base

from core.config import settings


engine = create_engine(
    settings.DATABASE_URL,
    echo=True
)


SessionLocal = sessionmaker(
    autocommit = False,
    autoflush= False,
    bind= engine
)

Base = declarative_base()

def get_db():
    db = SessionLocal()

    try:
        yield db

    finally:
        db.close()


def check_mysql():
    try:
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))

        print("MySql connected successfully")
        return True

    except Exception as e:
        print("MySQl connection Failed", e)
        return False
    