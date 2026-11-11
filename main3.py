from fastapi import FastAPI
from pydantic import EmailStr,Field,BaseModel


app=FastAPI(title="Birthday Messaging")

@app.get('/')
def home():
    return{
        f"welcome to Birthday messaging"
    }

class StudentBio(BaseModel):
    name: str
    regnumber: str=Field(max_length=15)
    email: EmailStr

class StudentBioResponse(BaseModel):
    name:str
    regnumber: str
    email:EmailStr
    status:str



@app.post("/bio/",status_code=201,response_model=StudentBioResponse)
def add_student_record(studentbio:StudentBio):
    return{
        "status":"created",
        "name":studentbio.name,
        "email":str(studentbio.email),
        "regnumber":studentbio.regnumber,

    }




