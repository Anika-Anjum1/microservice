from database import Base1
from sqlalchemy import Column, Integer, String, Date,BigInteger, ForeignKey
from sqlalchemy.orm import relationship

class user_info(Base1):
    __tablename__ = "user_info"
    __table_args__ = {'extend_existing': True}

    user_id = Column(Integer, primary_key=True, index=True)
    user_name = Column(String, nullable=True)
    email = Column(String, unique=True, nullable=True)
    active_status = Column(String, nullable=True)
    entry_timestamp = Column(Date, nullable=True)
    entered_by = Column(Integer, nullable=True)
    updated_by = Column(Integer, nullable=True)
    update_timestamp = Column(Date, nullable=True)
    password = Column(String, nullable=True)

