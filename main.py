from fastapi import FastAPI, HTTPException, Request,Depends,status
from fastapi.responses import JSONResponse
from model import *
import httpx
from fastapi.responses import JSONResponse
from jose import JWTError, jwt
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from user_database1 import *
from fastapi.responses import HTMLResponse

app = FastAPI()

from fastapi.security import OAuth2PasswordBearer
SERVICE_A_URL = "http://127.0.0.1:8001"
SERVICE_B_URL = "http://127.0.0.1:8002"
Auth_URL="http://127.0.0.1:8003"
SECRET_KEY = "your-secret-key"
ALGORITHM = "HS256"

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="http://127.0.0.1:8003/token")
print(dir(oauth2_scheme))

"""
AUTH_SERVICE_URL = "http://127.0.0.1:8003/verify"

async def verify_token(token: str = Depends(oauth2_scheme)):
    
    async with httpx.AsyncClient() as client:
        response = await client.get(AUTH_SERVICE_URL, params={"token": token})
        if response.status_code != 200:
            return {"a"}
        return response.json()



"""

def verify_token1(authorization: str = Depends(oauth2_scheme)):
    try:
        
        payload = jwt.decode(authorization, SECRET_KEY, algorithms=["HS256"])
        print(authorization)
        print(payload)

        if not isinstance(payload, dict):
            raise HTTPException(status_code=401, detail="Invalid token format")
        return payload
    except Exception as e:
        raise HTTPException(status_code=401, detail="Invalid or expired token")


@app.get("/v1/app1")
async def service_a_protected(payload: dict = Depends(verify_token1),db: Session = Depends(get_db)):

    user_au = payload.get('sub', None)  
    user_r=db.query(User_info.user_name).filter(User_info.user_name==user_au).scalar()
    print(user_au)
    print(user_r)
    if not user_r:
        return{
            "status":404,
            "message":"Not authorized"
        }
    else:
     async with httpx.AsyncClient() as client:
        response = await client.get(f"{SERVICE_A_URL}/v1/app1")

        return response.json()





@app.post("/token")
async def token_(cred: OAuth2PasswordRequestForm = Depends()):
    async with httpx.AsyncClient() as client:
        response = await client.post(f"{Auth_URL}/token", data={"username": cred.username, "password": cred.password})
    return response.json()



@app.get("/v1.0/app1")
async def get_app21():
    async with httpx.AsyncClient() as client:
        response = await client.get(f"{SERVICE_A_URL}/v1/app1")
    return response.json()


@app.post("/v1/app1")
async def add_app1(user: dict):
    async with httpx.AsyncClient() as client:
        response = await client.post(f"{SERVICE_A_URL}/v1/app1", json=user)
    return response.json()

@app.get("/v1/app2")
async def get_app2():
    async with httpx.AsyncClient() as client:
        response = await client.get(f"{SERVICE_B_URL}/v1/app2")
    return response.json()

@app.post("/v1/app2")
async def add_app2(product: dict):
    async with httpx.AsyncClient() as client:
        response = await client.post(f"{SERVICE_B_URL}/v1/app2", json=product)
    return response.json()

@app.delete("/v1/app2/{id}")
async def dlt_app2(id:int,product: dict):
    async with httpx.AsyncClient() as client:
        response = await client.post(f"{SERVICE_B_URL}/v1/app2/{id}", json=product)
    return response.json()


@app.delete("/v1/app1/{id}")
async def dlt_app1(id:int,user: dict):
    async with httpx.AsyncClient() as client:
        response = await client.post(f"{SERVICE_B_URL}/v1/app2/{id}", json=user)
    return response.json()



DJANGO_BACKEND_URL = "http://127.0.0.1:8004"

@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    token = request.headers.get('authorization')

    headers = {}
    if token:
        headers['authorization'] = token

    async with httpx.AsyncClient(follow_redirects=True) as client:
        response = await client.get(f"{DJANGO_BACKEND_URL}/", headers=headers)

    return HTMLResponse(content=response.text, status_code=response.status_code)