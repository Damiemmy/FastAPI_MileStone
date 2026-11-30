from fastapi import FastAPI,HTTPException,status
from sqlalchemy import create_engine,String
from pydantic import EmailStr,Field,BaseModel
from sqlalchemy.orm import (
    sessionmaker
)

app=FastAPI()

DATABASE_URL="sqlite:///./birthday.db"

engine=create_engine(
    DATABASE_URL
)

SessionLayer=sessionmaker(
    bind=engine,
    autocommit=False,
    autoflush=False
)

class Books(BaseModel):
    id: int
    title:str=Field(maxlength=20)
    publisher_email:EmailStr

class BooksResponse(BaseModel):
    id: int
    title:str
    status: str

books=[
    {
        "id":1,
        "title":"talk like ted"
    },
    {
        "id":2,
        "title":"48 laws of power"
    },
    {
        "id":3,
        "title":"how to talk to anyone,anytime,anywhere"
    }

]


@app.get("/")
def home():
    return {
        f"welcome to Birthday Messaging"
    }

@app.get("/books")
def get_books():
    for book in books:
        print(f"book_id: {book['id']} and book_name: {book['title']}")
    return (
        
        {
            "message":"books fetched successfully",
            "data":books
        }
    )

@app.post("/create_books/",status_code=201,response_model=BooksResponse)
def create_book(books:Books):

    return {
        "id":books.id,
        "title":books.title,
        "status": "book successfully created"
    }
        
        
