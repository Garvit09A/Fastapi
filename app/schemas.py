from pydantic import BaseModel,EmailStr
from typing import Optional

class Post(BaseModel):
    title:str
    content:str
    published:bool =True

class UserCreate(BaseModel):
    email:EmailStr
    password:str
class UserOut(BaseModel):
    email:EmailStr
    id:int
    class Config:
        orm_mode=True


class UserLogin(BaseModel):
    email:EmailStr
    password:str

class Token(BaseModel):
    access_token:str
    token_type:str

class TokenData(BaseModel):
    id: str
