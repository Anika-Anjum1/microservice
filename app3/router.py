from fastapi import FastAPI, HTTPException, Request,Depends,status
from fastapi.responses import JSONResponse
from oauth import *
from pydantic import BaseModel
from model_schema.model import *
app = FastAPI()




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













@app.post("/token")
async def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
  try:
    user = authenticate_user(db, form_data.username, form_data.password)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data={"sub": user.user_name}, expires_delta=access_token_expires
    )
    refresh_token = create_refresh_token(data={"sub": user.user_name})

    return {"access_token": access_token,"refresh_token": refresh_token,  "token_type": "bearer","duration":f'Token is going to expired after {ACCESS_TOKEN_EXPIRE_MINUTES} minutes'}
  except Exception as e:
        raise HTTPException(status_code=500, detail=f"An error occurred: {str(e)}")
  






class TokenRequest(BaseModel):
    token: str



    

    
@app.get("/verify1")
def verify_token2(authorization: str = Depends(oauth2_scheme)):
    try:

        payload = jwt.decode(authorization, SECRET_KEY, algorithms=["HS256"])

        if not isinstance(payload, dict):
            raise HTTPException(status_code=401, detail="Invalid token format")
        return {"valid":True,"data":payload["sub"]}
    except Exception as e:
        raise HTTPException(status_code=401, detail="Invalid or expired token")


@app.get("/token/refresh")
def refresh_token(request: Request, db: Session = Depends(get_db), token: str = Depends(oauth2_scheme)):
    refresh_token = token  
    try:
        payload = jwt.decode(refresh_token, SECRET_KEY, algorithms=[ALGORITHM])
        username: str = payload.get("sub")
        if username is None:
            raise HTTPException(status_code=401, detail="Invalid refresh token")
        
        user = db.query(User_info).filter(User_info.user_name == username).first()
        if user is None:
            raise HTTPException(status_code=401, detail="Invalid refresh token")
    except jwt.JWTError:
        raise HTTPException(status_code=401, detail="Invalid refresh token")

    access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data={"sub": username}, expires_delta=access_token_expires
    )
    return {"access_token": access_token, "token_type": "bearer","duration": "30 min"}