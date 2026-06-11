

from fastapi import APIRouter
from blog import models, schemas
from sqlalchemy.orm import Session
from fastapi import Depends, status, HTTPException
from ..database import get_db
from ..repository import user


router = APIRouter(
    prefix="/user",
    tags=["Users"]
)


@router.post("/",status_code=status.HTTP_201_CREATED,response_model=schemas.ShowUser, tags=["Users"])
def create_user(request: schemas.User,db: Session = Depends(get_db)):
    return user.create(request, db)
   

@router.get("/",response_model=list[schemas.ShowUser], tags=["Users"])
def get_all_users(db: Session = Depends(get_db)):
    return user.get_all(db)
    
@router.get("/{id}",response_model=schemas.ShowUser, tags=["Users"])
def get_user(id: int, db: Session = Depends(get_db)):
    return user.get_user(id, db)
