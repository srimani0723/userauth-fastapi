
from jose import JWTError,jwt
from datetime import datetime,timedelta,timezone

SECRET_KEY = "USERAUTH"

ALGO = "HS256"
EXPIRY = 30

def create_token(data:dict):
    expire = datetime.now(timezone.utc)+timedelta(days=EXPIRY)
    payload = data.copy()
    payload.update({"exp":expire})
    return jwt.encode(payload,SECRET_KEY,algorithm=ALGO)

def verify_jwt_token(token:str):
    try:
        return jwt.decode(token,SECRET_KEY,algorithms=[ALGO])
    except JWTError:
        return None
