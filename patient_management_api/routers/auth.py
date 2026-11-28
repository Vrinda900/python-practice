from fastapi import APIRouter,HTTPException,Depends
from sqlalchemy.orm import Session
from fastapi.responses import JSONResponse
from sqlalchemy.exc import IntegrityError
from fastapi.security import OAuth2PasswordRequestForm
from security import hash_password,verify_password, create_token
from database import get_db
from models import Users_DB
from schemas import UserCreate

router = APIRouter(tags=["auth"])

@router.post("/login")
def login(form:OAuth2PasswordRequestForm=Depends(),db:Session=Depends(get_db)):
    user=db.query(Users_DB).filter(Users_DB.username==form.username).first()
    if user is None or not verify_password(form.password, user.hashed_password):
        raise HTTPException(status_code=401,detail="Incorrect username or password",headers={"WWW-Authenticate":"Bearer"},)
    return {"access_token":create_token(form.username),"token_type":"bearer"}

@router.post("/register")
def register(user:UserCreate,db:Session=Depends(get_db)):
    new_user=Users_DB(username=user.username,hashed_password=hash_password(user.password))
    db.add(new_user)
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=409,detail="Username already taken")
    return JSONResponse(status_code=201, content={"message":"user registered successfully"})