from database import Base
from sqlalchemy import Column, Integer, String, Date,ForeignKey
class Payment(Base):
    __tablename__ = "payment"
    id=Column(Integer,primary_key=True)
    user_id = Column(Integer, nullable=True)
    amount=Column(Integer,nullable=True)
    status=Column(String,nullable=True)