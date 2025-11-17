from pydantic import BaseModel,EmailStr

class SignUpReq(BaseModel):
    email:EmailStr
    name:str
    password:str

class LoginReq(BaseModel):
    email:EmailStr
    password:str

class SignUpRes(BaseModel):
    email:EmailStr
    name:str

class LoginRes(BaseModel):
    jwt_token:str