import jwt
from django.conf import settings
from starlette.exceptions import HTTPException
#from jwt.exceptions import ExpiredSignatureError, InvalidTokenError


SECRET_KEY = "your-secret-key"
def verify_token(token):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=["HS256"])
        return payload  
    #except ExpiredSignatureError:
       # return None
    #except InvalidTokenError:
       # return None
    except Exception as e:
            raise HTTPException(status_code=500, detail=f"An error occurred: {str(e)}") 
import requests

def verify_token_via_auth_service(token):
    try:
        response = requests.post("http://app3-service-url/verify1", json={"token": token})
        if response.status_code == 200:
            return response.json()  
        return None
    except requests.RequestException:
        return None