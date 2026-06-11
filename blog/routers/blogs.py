from fastapi import APIRouter
from blog import models, schemas, oauth2
from sqlalchemy.orm import Session
from fastapi import Depends, status, Response, HTTPException
from ..database import get_db, engine
from ..repository import blog


router = APIRouter(
    prefix="/blog",
    tags=["Blogs"]
)


@router.post("/", status_code=status.HTTP_201_CREATED, response_model=schemas.ShowBlog)
def create(request: schemas.Blog, db: Session = Depends(get_db),
             current_user: schemas.User = Depends(oauth2.get_current_user)):
    return blog.create(request, db)
   

@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
def delete(id: int, db: Session = Depends(get_db),
             current_user: schemas.User = Depends(oauth2.get_current_user)):
    return blog.delete(id, db)
    
@router.put("/{id}", status_code=status.HTTP_202_ACCEPTED)
def update(id: int, request: schemas.Blog, db: Session = Depends(get_db),
             current_user: schemas.User = Depends(oauth2.get_current_user)):
    return blog.update(id, request, db)
    
    

@router.get("/",response_model=list[schemas.ShowBlog])
def get_all(db: Session = Depends(get_db),
             current_user: schemas.User = Depends(oauth2.get_current_user)):
    return blog.get_all(db)
    
@router.get("/{id}", status_code=status.HTTP_200_OK,response_model=schemas.ShowBlog, tags=["Blogs"])
def get_blog(id: int, response: Response, db: Session = Depends(get_db),
             current_user: schemas.User = Depends(oauth2.get_current_user)):
    return blog.get_blog(id, db, response)
 

