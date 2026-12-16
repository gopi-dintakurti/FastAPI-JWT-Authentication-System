from database import SessionLocal
from sqlalchemy.orm import Session
from fastapi import Depends,Request
from models import User
import jwt
from jwt import InvalidTokenError

def get_connection():
    db=SessionLocal()    
    try:
        yield db
    finally:
        db.close()
        
from dotenv import load_dotenv
load_dotenv()
import os
      
        
SECREAT_KEY=os.getenv("SECREAT_KEY")
ALGORITHM=os.getenv("ALGORITHM")



def get_logged_user(req:Request,db:Session=Depends(get_connection)):
    access_token = req.cookies.get("access_token")
    if not access_token:
        return None
    try:
        logged_user = jwt.decode(
                access_token,
                SECREAT_KEY,
                algorithms=[ALGORITHM]
            )
    except InvalidTokenError:
        return None
        
    user_id = logged_user.get("user_id")
    user = db.query(User).filter(
        User.id==user_id
    ).first()
    
    return user