
from .. import models,schemas,utils,oauth2
from fastapi import  Depends, FastAPI,Response,status,HTTPException,APIRouter
from sqlalchemy.orm import Session
from ..database import get_db

router=APIRouter(
    prefix="/posts",
    tags=["Posts"]
)

@router.get("/")
def get_posts(db:Session=Depends(get_db),user_id:int=Depends(oauth2.get_current_user)):
    # cursor.execute("""select * from posts""")
    # posts=cursor.fetchall()
    # print(get_current_user)
    posts=db.query(models.Post).all()
    print(posts)
    return {"message": posts}

@router.get("/{id}")
def get_posts(id:int,response:Response,db:Session=Depends(get_db)):
    # cursor.execute("""select * from posts where id = %s""",str(id))
    # post=cursor.fetchone()
    
    post=db.query(models.Post).filter(models.Post.id==id).first()
    if not post:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="Post doesn't exits")
    # response.status_code=status.HTTP_404_NOT_FOUND
    return {"message": post}

@router.post("/",status_code=status.HTTP_201_CREATED,)
def create_posts(new_post:schemas.Post,db:Session=Depends(get_db)):
    # cursor.execute("""Insert into posts (title,content,published) values(%s,%s,%s) returning *""",(new_post.title,new_post.content,new_post.published))
    # post=cursor.fetchone()
    # conn.commit()

    post1=models.Post(title=new_post.title,content=new_post.content,published=new_post.published)
    # post1=models.Post(**new_post.dict())
    db.add(post1)
    db.commit()
    db.refresh(post1)
    return {"message": post1}


@router.delete("/{id}")
def delete_posts(id:int,response:Response,db:Session=Depends(get_db)):
    # cursor.execute("""delete from posts where id = %s returning *""",str(id))
    # post=cursor.fetchone()
    # print(post)
    # conn.commit()
    
    post=db.query(models.Post).filter(models.Post.id==id)
    if not post.first():
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="Post doesn't exits")
    # response.status_code=status.HTTP_404_NOT_FOUND
    post.delete(synchronize_session=False)
    db.commit()
    return Response(status_code=status.HTTP_204_NO_CONTENT)

@router.put("/{id}")
def update_posts(id:int,response:Response,new_post:schemas.Post,db:Session=Depends(get_db)):
    # cursor.execute("""update posts set title= %s,content=%s,published=%s where id =%s returning *""",(new_post.title,new_post.content,new_post.published,str(id)))
    # post=cursor.fetchone()
    # conn.commit()
    
    post=db.query(models.Post).filter(models.Post.id==id)
    if not post.first():
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="Post doesn't exits")
    # response.status_code=status.HTTP_404_NOT_FOUND
    post.update(new_post.model_dump(),synchronize_session=False)
    db.commit()
    return {"message": new_post}