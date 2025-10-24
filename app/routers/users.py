
from .. import models,schemas,utils
from fastapi import  Depends, FastAPI,Response,status,HTTPException,APIRouter
from sqlalchemy.orm import Session
from ..database import get_db

router=APIRouter(
    prefix="/users",
    tags=["Users"]
)

@router.post("/",status_code=status.HTTP_201_CREATED,response_model=schemas.UserOut)
def create_user(user:schemas.UserCreate,db:Session=Depends(get_db)):
    # cursor.execute("""Insert into posts (title,content,published) values(%s,%s,%s) returning *""",(new_post.title,new_post.content,new_post.published))
    # post=cursor.fetchone()
    # conn.commit()
    # print(**user.model_dump())
    # return
    
    hashed_password=utils.hash(user.password)
    user.password=hashed_password

    user_new=models.User(**user.model_dump())
    # post1=models.Post(**new_post.dict())
    db.add(user_new)
    db.commit()
    db.refresh(user_new)
    return user_new


@router.get("/{id}")
def get_users(id:int,response:Response,db:Session=Depends(get_db)):
    # cursor.execute("""select * from posts where id = %s""",str(id))
    # post=cursor.fetchone()
    
    user=db.query(models.User).filter(models.User.id==id).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="Post doesn't exits")
    # response.status_code=status.HTTP_404_NOT_FOUND
    return user