from fastapi import BaseModel,Depends,HTTPException,FastAPI
from pydantic import BaseModel,EmailStr,Field


app=FastAPI(title="Birthday Messaging")


def get_current_user():
    user={
        "id":1,
        "name":"Damisa",
        "is_authenticated":True
    }

    if not user["is_authenticated"]:
        raise HTTPException(
            status_code=401,
            detail="Authentication required"
        )

    return user


@app.get("/")
def home():
    return{
        f"welcome to birthday messaging"
    }



@app.get("/profile")
def get_user_profile(user:dict=Depends(get_current_user)):
    return{
        "description":"Welcome to your Profile",
        "user":user
    }


