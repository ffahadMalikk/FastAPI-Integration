
from contextvars import Token
from datetime import timedelta

from fastapi import APIRouter
from fastapi.security import  OAuth2PasswordRequestForm

from blog.repository import user

from ..token import ACCESS_TOKEN_EXPIRE_MINUTES, create_access_token

from .. import schemas, database, models, token
from sqlalchemy.orm import Session
from fastapi import Depends, status, Response, HTTPException
from ..database import get_db
from ..hashing import Hash

router = APIRouter(
    prefix="/auth",
    tags=["Authentication"]
)

@router.post("/login")
def login(request: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    user = db.query(models.User).filter(models.User.email == request.username).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Invalid username or password")
    if not Hash.verify_password(request.password, user.password):
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Invalid username or password")
    
    access_token = token.create_access_token(
        data={"sub": user.email} )
    return {"access_token": access_token, "token_type": "bearer"}