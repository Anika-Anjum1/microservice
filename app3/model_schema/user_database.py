from sqlalchemy import create_engine,Column, Integer, String, Date,ForeignKey
from sqlalchemy.ext.declarative import declarative_base

from sqlalchemy.orm import sessionmaker,Session



#DATABASE_URL = "postgresql://postgres:1234@localhost:5432/uinfo"
DATABASE_URL= "postgresql://postgres:1234@host.docker.internal:5432/uinfo"
engine = create_engine(DATABASE_URL)
SessionLocal2 = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()



def get_db():
    db = SessionLocal2()
    try:
        yield db
    finally:
        db.close()