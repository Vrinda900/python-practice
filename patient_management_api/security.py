import os
from datetime import datetime, timedelta, timezone
import jwt
from jwt.exceptions import InvalidTokenError
from dotenv import load_dotenv
from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from pwdlib import PasswordHash
from sqlalchemy.orm import Session
from database import get_db
from models import Users_DB

load_dotenv()
SECRET_KEY=os.getenv("SECRET_KEY")
if not SECRET_KEY:
    raise RuntimeError("SECRET_KEY is not set in .env")
ALGORITHM="HS256"
ACCESS_TOKEN_EXPIRE_MINUTES=30

password_hash=PasswordHash.recommended()
oauth2_scheme=OAuth2PasswordBearer(tokenUrl="login")

def hash_password(password:str)->str:
    return password_hash.hash(password)

def verify_password(plain_pwd,hashed_pwd)->bool:
    return password_hash.verify(plain_pwd,hashed_pwd)

def create_token(username:str)->str:
    expire=datetime.now(timezone.utc)+timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    payload={"sub":username,"exp":expire}
    token=jwt.encode(payload,SECRET_KEY,algorithm=ALGORITHM)
    return token

def verify_token(token:str=Depends(oauth2_scheme)):
    credentials_error=HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="Could not validate credentials",headers={"WWW-Authenticate": "Bearer"},)
    try:
        payload=jwt.decode(token,SECRET_KEY,algorithms=[ALGORITHM])
        username:str=payload.get("sub")
        if username is None:
            raise credentials_error
        return username
    except InvalidTokenError:
        raise credentials_error

def get_user(username:str =Depends(verify_token),db:Session=Depends(get_db)):
    user=db.query(Users_DB).filter(Users_DB.username==username).first()
    if user is None:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="Could not validate credentials",headers={"WWW-Authenticate": "Bearer"},)
    return user
    
