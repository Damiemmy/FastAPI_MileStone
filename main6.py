from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker

DATABASE_URL = "sqlite:///./birthday.db"

engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False}
)

SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
    autocommit=False
)

class Base(DeclarativeBase):
    pass





from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column

class Message(Base):
    __tablename__ = "messages"

    id: Mapped[int] = mapped_column(primary_key=True)
    recipient: Mapped[str] = mapped_column(String(255))
    content: Mapped[str] = mapped_column(String(1000))
    status: Mapped[str] = mapped_column(
        String(50),
        default="pending"
    )

Base.metadata.create_all(bind=engine)

from sqlalchemy.orm import Session

def get_db():
    db = SessionLocal()

    try:
        yield db
    finally:
        db.close()


from pydantic import BaseModel, ConfigDict, Field

class MessageCreate(BaseModel):
    recipient: str
    content: str = Field(min_length=1, max_length=1000)

class MessageResponse(BaseModel):
    id: int
    recipient: str
    content: str
    status: str

    model_config = ConfigDict(from_attributes=True)



from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy import select

app = FastAPI()

@app.post("/messages", response_model=MessageResponse, status_code=201)
def create_message(
    payload: MessageCreate,
    db: Session = Depends(get_db)
):
    message = Message(
        recipient=payload.recipient,
        content=payload.content
    )

    db.add(message)
    db.commit()
    db.refresh(message)

    return message


@app.get("/messages", response_model=list[MessageResponse])
def get_messages(db: Session = Depends(get_db)):
    messages = db.scalars(select(Message)).all()
    return messages


@app.get("/messages/{message_id}", response_model=MessageResponse)
def get_message(message_id: int, db: Session = Depends(get_db)):
    message = db.get(Message, message_id)

    if message is None:
        raise HTTPException(status_code=404, detail="Message not found")

    return message