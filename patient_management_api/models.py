from sqlalchemy import Column, String, Integer, Float
from database import Base

class PatientDB(Base):
    __tablename__="patient"
    id=Column(String,primary_key=True)
    name=Column(String)
    city=Column(String)
    age =Column(Integer)
    gender=Column(String)
    height=Column(Float)
    weight=Column(Float)

class Users_DB(Base):
    __tablename__="users"
    username=Column(String,primary_key=True)
    hashed_password=Column(String,nullable=False)

