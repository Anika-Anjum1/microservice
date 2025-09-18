
from database import Base
from sqlalchemy import Column, Integer, String, Date,ForeignKey



class User(Base):
    __tablename__ = "users"
    __table_args__ = {'extend_existing': True}

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=True)
    email = Column(String, unique=True,  nullable=True)