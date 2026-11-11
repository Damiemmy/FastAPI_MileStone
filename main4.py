from fastapi import FastAPI
from pydantic import EmailStr,BaseModel,Field


app=FastAPI(title="Birthday Messaging")

class BirthdayMessage(BaseModel):
    recipient_name: str=Field(max_length=50)
    recipient_email:EmailStr
    message:str

@app.get("/")
def home():
    return{
        f"Welcome to Birthday messsaging"
    }

class CreateBirthdayMessageResponse(BaseModel):
    status: str
    recipient_name: str
    recipient_email:EmailStr
    message:str

@app.post("/post/",status_code=201,response_model=CreateBirthdayMessageResponse)
def CreateBirthdayMessage(birthdaymessage:BirthdayMessage):
    return{
        "status": "201",
        "recipient_name" : birthdaymessage.recipient_name,
        "recipient_email" : birthdaymessage.recipient_email,
        "message" : birthdaymessage.message
    }



@app.get("/profile")
def get_profile(user: dict = Depends(get_current_user)):
    return {
        "message": "Welcome to your profile",
        "user": user
    }
