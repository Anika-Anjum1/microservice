from sqlalchemy import create_engine,Column, Integer, String, Date,ForeignKey
from sqlalchemy.ext.declarative import declarative_base

from sqlalchemy.orm import sessionmaker,Session



DATABASE_URL1 = "postgresql://postgres:1234@localhost:5432/uinfo"
engine1 = create_engine(DATABASE_URL1)
SessionLocal2 = sessionmaker(autocommit=False, autoflush=False, bind=engine1)

Base1 = declarative_base()



def get_db1():
    db = SessionLocal2()
    try:
        yield db
    finally:
        db.close()