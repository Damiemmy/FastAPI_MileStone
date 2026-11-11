from pydantic import BaseModel, EmailStr,Field
from fastapi import FastAPI

app=FastAPI(title="BirthdayMessaging API")


class Student(BaseModel):
    name: str=Field(min_length=1,max_length=30)
    email: EmailStr
    message:str

class BirthdayMessageCreate(BaseModel):
    recepient_name: str = Field(max_length=50)
    recepient_email: EmailStr
    message: str = Field(max_length=2000)


@app.post("/message/",status_code=201)
def create_birthday_message(birthdaymessage : BirthdayMessageCreate ):
    return{
        "status":"201",
        "recepient name":birthdaymessage.recepient_name,
        "recepient email":birthdaymessage.recepient_email,
        "message":birthdaymessage.message,
    }

# @app.post("/messages", status_code=201)
# def create_message(message: BirthdayMessageCreate):
#     return {
#         "status": "created",
#         "recipient_name": message.recipient_name,
#         "recipient_email": str(message.recipient_email),
#         "message": message.message,
#     }