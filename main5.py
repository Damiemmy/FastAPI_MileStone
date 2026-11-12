from fastapi import Depends,HTTPException,FastAPI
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


class StudentBio(BaseModel):
    name:str
    regnumber:str=Field(max_length=15)
    email:EmailStr

class StudentBioResponse(BaseModel):
    name:str
    regnumber:str
    email:EmailStr
    status:str
    user:dict

@app.post("/bio/",status_code=201,response_model=StudentBioResponse)
def add_student_record(studentbio:StudentBio,user:dict=Depends(get_current_user)):
    return{
        "status":"created",
        "name":studentbio.name,
        "email":str(studentbio.email),
        "regnumber":studentbio.regnumber,
        "user":user
    }