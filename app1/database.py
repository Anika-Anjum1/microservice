from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

#DATABASE_URL = "postgresql://postgres:1234@localhost:5432/microservice1_1"
DATABASE_URL = "postgresql://postgres:1234@host.docker.internal:5432/microservice1_1"
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)



#DATABASE_URL1 = "postgresql://postgres:1234@localhost:5432/uinfo"

DATABASE_URL1 = "postgresql://postgres:1234@host.docker.internal:5432/uinfo"
engine1 = create_engine(DATABASE_URL1)
SessionLocal2 = sessionmaker(autocommit=False, autoflush=False, bind=engine1)


Base = declarative_base()
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


Base1 = declarative_base()



def get_db1():
    db = SessionLocal2()
    try:
        yield db
    finally:
        db.close()