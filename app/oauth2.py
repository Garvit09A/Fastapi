from jose import JWTError,jwt
from datetime import datetime,timedelta,timezone
from . import schemas
from fastapi import Depends,status,HTTPException
from fastapi.security import OAuth2PasswordBearer

oauth2_scheme=OAuth2PasswordBearer(tokenUrl='login')

Secet_key="My name"
alogrithm1="HS256"
access_token_expire_minutes=30


def create_access_token(data:dict):
    to_encode=data.copy()

    expire=datetime.now(timezone.utc)+timedelta(minutes=access_token_expire_minutes)
    to_encode.update({"exp":expire})

    encoded_jwt=jwt.encode(to_encode,Secet_key,algorithm=alogrithm1)

    return encoded_jwt

def verify_access_token(token:str,credentials_exception):
    try:   
        payload=jwt.decode(token,Secet_key,algorithms=[alogrithm1])
        id:str=payload.get("user_id")
        print(id)
        if id is None:
            raise credentials_exception
        token_data=schemas.TokenData(id=str(id))
    except JWTError:
        raise credentials_exception
    return token_data
def get_current_user(token:str=Depends(oauth2_scheme)):
    credentails_exception1=HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail=f"Could not validate creds",headers={"WWW-Authenticate":"Bearer"})
    return verify_access_token(token,credentails_exception1)

