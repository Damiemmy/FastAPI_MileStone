from fastapi import FastAPI
from pydantic import EmailStr,BaseModel,Field


app=FastAPI(title="Birthday Messaging")

