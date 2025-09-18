from fastapi import FastAPI, Depends,HTTPException,Header,Request
from crud import *
import httpx
from fastapi.responses import JSONResponse
import requests


token_verifier="http://127.0.0.1:8003/verify1"
app1=FastAPI()
from loguru import logger
from log import setup_logging
from fastapi.responses import JSONResponse
setup_logging(directory=".", size_in_mb=5, file_name="app.log")





@app1.middleware("http")
async def log_requests(request: Request, call_next):
    logger.info(f"Incoming request: {request.method} {request.url}")

    response = await call_next(request)

    logger.info(f"Response status: {response.status_code} for {request.method} {request.url}")
    return response












@app1.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    logger.error(f"Unhandled error for {request.method} {request.url}: {exc}")
    return JSONResponse(
        status_code=500,
        content={"detail": "An internal server error occurred."}
    )











@app1.get("/v1/app22")
def get1(db:Session=Depends(get_db)):
    return get_data(db)

@app1.post("/v1/app2")
def post1(data:paybase,db:Session=Depends(get_db)):
    return post_data(data,db)

@app1.delete("/v1/app2/{id}")
def delete1(id:int,db:Session=Depends(get_db)):
    return delete_entry(id,db)


def verify_token22(authorization:str=Header(None)):
    print(authorization)
    if not authorization or not authorization.startswith("Bearer"):
        return {
            "status":404,
            "message":"No token"
        }
    token=authorization.split(" ")[1]
    print(token)
    response = requests.get(token_verifier, headers={"Authorization": f"Bearer {token}"})
    print(response)
    if response.status_code != 200:
        raise HTTPException(status_code=401, detail="Invalid token")
    
    return response.json()

    
@app1.get("/v1/app2")
def secure_endpoint(user: dict = Depends(verify_token22),db:Session=Depends(get_db)):
    return get_data(db)