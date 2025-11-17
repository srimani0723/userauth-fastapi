from fastapi import APIRouter,Request
from .auth_controller import handle_signup,handle_login
from .shemas import SignUpReq,LoginReq

router = APIRouter()
    
@router.post("/signup")
async def signup(request:SignUpReq):
    return await handle_signup(request.model_dump())
    
@router.post("/login")
async def login(request:LoginReq):
    return await handle_login(request.model_dump())