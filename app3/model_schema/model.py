from .user_database import Base
from sqlalchemy import Column, Integer, String, Date,BigInteger, ForeignKey
from sqlalchemy.orm import relationship
class User_info(Base):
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


    roles = relationship("UsersRole", back_populates="user")


class Role(Base):  
    __tablename__ = "role"
    __table_args__ = {'extend_existing': True}

    roll_id = Column(Integer, primary_key=True, index=True)
    roll_name = Column(String, index=True, nullable=False)
    description = Column(String, nullable=True)
    active_status = Column(String, nullable=True)
    order_id = Column(Integer, nullable=True)
    entered_by = Column(Integer, nullable=True)
    entry_timestamp = Column(Date, nullable=True)
    updated_by = Column(Integer, nullable=True)
    update_timestamp = Column(Date, nullable=True)
    company_no = Column(String, nullable=True)

   
    users = relationship("UsersRole", back_populates="role")


class UsersRole(Base):
    __tablename__ = 'users_role'
    __table_args__ = {'extend_existing': True}

    users_role = Column(BigInteger, primary_key=True, nullable=False)
    user_id = Column(BigInteger, ForeignKey('user_info.user_id'), nullable=False)
    user_name = Column(String, nullable=True)
    roll_id = Column(Integer, ForeignKey('role.roll_id'), nullable=True)  
    entered_by = Column(Integer, nullable=True)
    entry_timestamp = Column(Date, nullable=True)
    updated_by = Column(Integer, nullable=True)
    update_timestamp = Column(Date, nullable=True)
    app_no = Column(String, nullable=True)


    user = relationship("User_info", back_populates="roles")
    role = relationship("Role", back_populates="users")
