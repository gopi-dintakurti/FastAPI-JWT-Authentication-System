from fastapi import Request,Form,Depends
from fastapi.responses import RedirectResponse
from sqlalchemy.orm import Session
from dependencies import get_connection
import jwt
from pwdlib import PasswordHash
from models import User
from fastapi.templating import Jinja2Templates



from fastapi import APIRouter
router = APIRouter()

templates=Jinja2Templates(
    directory="templates"
)


password_hash = PasswordHash.recommended()

def hash_passwowd(original_pwd):
    hased_pwd = password_hash.hash(original_pwd)
    return hased_pwd

def verify_pwd(orginal_pwd,hash):
    return password_hash.verify(orginal_pwd,hash)


@router.get("/register")
def register_form(req:Request):
    return templates.TemplateResponse(
        request=req,
        name="register.html",
        context={}
    )


@router.post("/register")
def register_detials(
    req:Request,
    uname:str=Form(),
    email:str=Form(),
    pwd:str=Form(),
    cpwd:str=Form(),
    db:Session=Depends(get_connection)
):
    
    if pwd != cpwd:
        return templates.TemplateResponse(
            request=req,
            name="register.html",
            context={"msg":"Password and Confirm Password are not Same !!!"}
        )
    
    existing_user = db.query(User).filter(
        (User.user_name == uname )|(User.email == email)
    ).first()
    
    if existing_user:
        return templates.TemplateResponse(
            request=req,
            name="register.html",
            context={"msg":"User name or Email is already exists !!!"}
        )
        
    hash_pwd=hash_passwowd(pwd)
    
    user=User(
        user_name=uname,
        email=email,
        password=hash_pwd
    )
    
    db.add(user)
    db.commit()
    db.refresh(user)
    
    return RedirectResponse("/login", status_code=303)


@router.get("/login")
def logining_page(req:Request):
    return templates.TemplateResponse(
        request=req,
        name="login.html",
        context={}
    )

from dotenv import load_dotenv
load_dotenv()
import os
from datetime import datetime,timezone,timedelta

SECREAT_KEY=os.getenv("SECREAT_KEY")
ALGORITHM=os.getenv("ALGORITHM")

def create_token(user_id):
    payload={
        "user_id":user_id,
        "exp":datetime.now(timezone.utc)+timedelta(seconds=30)
    }
    access_token = jwt.encode(
        payload,
        SECREAT_KEY,
        algorithm=ALGORITHM,
    )
    
    return access_token

@router.post("/login")
def login_details(
    req:Request,
    uname=Form(),
    pwd=Form(),
    db:Session=Depends(get_connection)
):
    user = db.query(User).filter(
        User.user_name==uname
    ).first()
    
    if not user :
        return{
                "msg":"invalid user name or password"
            }
        
    if not verify_pwd(pwd,user.password):
       return {"Msg":"Invalid Password"}
    
    access_token = create_token(user.id)
    res =RedirectResponse("/",status_code=303)
    
    res.set_cookie(
        key="access_token",
        value=access_token,
        httponly=True,
        samesite="lax"
    )
    return res


@router.get("/logout")
def logout(req:Request,db:Session=Depends(get_connection)):
    
    access_token = req.cookies.get("access_token")
   
    
    res= RedirectResponse(url="/login",status_code=303)
    res.delete_cookie("access_token")
    return res