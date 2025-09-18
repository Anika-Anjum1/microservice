from fastapi import FastAPI, Depends,HTTPException,Request

from u_model import user_info
from crud import get_data
import httpx
from fastapi.security import OAuth2PasswordBearer
import httpx
import asyncio
from jose import JWTError, jwt
from database import *
from model import *
from sqlalchemy.orm import Session
from schema import *
app=FastAPI()
SECRET_KEY = "your-secret-key"

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="http://127.0.0.1:8003/token")



from loguru import logger
from log import setup_logging
from fastapi.responses import JSONResponse
setup_logging(directory=".", size_in_mb=5, file_name="app.log")











@app.middleware("http")
async def log_requests(request: Request, call_next):
    logger.info(f"Incoming request: {request.method} {request.url}")

    response = await call_next(request)

    logger.info(f"Response status: {response.status_code} for {request.method} {request.url}")
    return response












@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    logger.error(f"Unhandled error for {request.method} {request.url}: {exc}")
    return JSONResponse(
        status_code=500,
        content={"detail": "An internal server error occurred."}
    )








@app.get("/v1/app1")
def get1(db:Session=Depends(get_db)):
    return get_data(db)

@app.post("/v1/app1")
def post1(data:Userbase,db:Session=Depends(get_db)):
    return post_data(data,db)

@app.delete("/v1/app1/{id}")
def delete1(id:int,db:Session=Depends(get_db)):
    return delete_entry(id,db)









def verify_token14(authorization: str = Depends(oauth2_scheme)):
    try:
        print(authorization)
        payload = jwt.decode(authorization, SECRET_KEY, algorithms=["HS256"])
        
        print(payload)

        if not isinstance(payload, dict):
            raise HTTPException(status_code=401, detail="Invalid token format")
        return payload
    except Exception as e:
        raise HTTPException(status_code=401, detail="Invalid expired token")





@app.get("/v1/app11")
async def get_data_from_service_an(payload: dict = Depends(verify_token14)):
    """Protected data from Service A that requires token authentication."""
    
    return {"message": "Secure data from Service A", "user": payload["sub"]}




@app.get("/v1/app12")
async def service_a_protecteds(payload: dict = Depends(verify_token14),db: Session = Depends(get_db),db1: Session = Depends(get_db1)):
    print(payload)

    user_au = payload.get('sub', None)  
    print(user_au)

    user_r=db1.query(user_info.user_name).filter(user_info.user_name==user_au).scalar()
    
    print(user_r)

    if not user_r:
        return{
            "status":404,
            "message":"Not authorized"
        }

    else:
        return get_data(db)
""""""