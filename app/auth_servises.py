from .security import hash_password,verify_password
from .jwt_handler import create_token
from .db import async_session_maker,User
from sqlalchemy import select
from fastapi import HTTPException, status

async def signup_user(email:str,name:str,password:str):
    async with async_session_maker() as session:
        # check if user exists
        result = await session.execute(
            select(User).where(User.email == email)
        )
        existing_user = result.scalar_one_or_none()
        if existing_user:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="User with this email already exists"
            )
        
        # create new user
        new_user = User(
            email=email,
            name=name,
            password=hash_password(password)
        )
        
        #try commiting
        try:
            session.add(new_user)
            await session.commit()
            await session.refresh(new_user)  # To get updated fields like id
        except Exception as e:
            await session.rollback()
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail=f"Database Error: {str(e)}"
            )
        
        return {
            "id": str(new_user.id),
            "email": new_user.email,
            "name": new_user.name,
            "registered_at":str(new_user.registered_at)
        }


async def login_user(email:str,password:str):
    async with async_session_maker() as session:
        result = await session.execute(
            select(User).where(User.email == email)
        )
        user = result.scalar_one_or_none()

        
        
        if not user:
            raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="User with this email does not exists"
            )

        if not verify_password(password, str(user.password)):
            raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Password Incorrect"
            )

        token = create_token({"sub": str(user.id)})
        return {"token": token}

    
        