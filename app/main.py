from typing import Optional
from fastapi import  Depends, FastAPI,Response,status,HTTPException
from fastapi.params import Body
from pydantic import BaseModel
import psycopg2
from psycopg2.extras import RealDictCursor
import time

from sqlalchemy.orm import Session
from . import models,schemas,utils
from .routers import users,posts,auth
from .database import engine,get_db


models.Base.metadata.create_all(bind=engine)

app=FastAPI()




app.include_router(posts.router)
app.include_router(users.router)
app.include_router(auth.router)

@app.get("/")
async def root():
    
    return {"message": "posts"}
  




