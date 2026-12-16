from database import Base
from sqlalchemy import Column,String,Integer
class User(Base):
    __tablename__="user"
    id=Column(Integer,primary_key=True,index=True)
    user_name=Column(String(100),nullable=False,unique=True)
    email=Column(String(100),nullable=False,unique=True)
    password=Column(String(100),nullable=False)