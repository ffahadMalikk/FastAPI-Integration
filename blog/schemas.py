from pydantic import BaseModel
from typing import List, Optional


class Blog(BaseModel):
    title: str
    body: str




class User(BaseModel):
    name:str
    email:str
    password:str


class BlogInUser(Blog):
    title: str
    body: str

    class Config:
        orm_mode = True


class ShowUser(BaseModel):
    id: int
    name: str
    email: str
    blogs: List[BlogInUser]

    class Config:
        orm_mode = True


class ShowBlog(BaseModel):
    id: int
    title: str
    body: str
    owner: ShowUser

    class Config:
        orm_mode = True

class Login(BaseModel):
    username: str
    password: str        


class Token(BaseModel):
    access_token: str
    token_type: str


class TokenData(BaseModel):
    email: Optional[str] = None
