from .auth_servises import signup_user,login_user


async def handle_signup(data:dict):
    print(data)
    email = data.get("email")
    password = data.get("password")
    name = data.get("name")
    
    if not all([email,name,password]):
        return {"error":"Missing required fields"}
    
    result = await signup_user(email,password,name)
    return result

async def handle_login(data:dict):
    email = data.get("email")
    password = data.get("password")
    
    if not all([email,password]):
        return {"error":"Missing required fields"}
    
    result = await login_user(email,password)
    return result