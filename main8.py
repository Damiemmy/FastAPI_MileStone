from pydantic import BaseModel, Field, ConfigDict
from sqlalchemy.orm import Mapped, mapped_column,DeclarativeBase,sessionmaker
from fastapi import FastAPI,HTTPException,Depends
from sqlalchemy import create_engine,String,select
from sqlalchemy.orm import Session



app=FastAPI()

DATABASE_URL="sqlite:///./birthday.db"

engine=create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread":False}
)

SessionLocal=sessionmaker(
    bind=engine,
    autoflush=False,
    autocommit=False
)

class Base(DeclarativeBase):
    pass

class Message(Base):
    __tablename__="messages"
    id: Mapped[int]=mapped_column(primary_key=True)
    recipient: Mapped[str]=mapped_column(String(225))
    content: Mapped[str]=mapped_column(String(225))
    status: Mapped[str]=mapped_column(String(225),default="pending")

def get_db():
    db=SessionLocal()

    try:
        yield db
    finally:
        db.close()


class MessageCreate(BaseModel):
    recipient:str
    content:str=Field(max_length=200)

class CreateMessageResponse(BaseModel):
    id:int
    recipient:str
    content:str
    status:str

    model_config=ConfigDict(from_attributes=True)


@app.get("/messages",response_model=list[CreateMessageResponse])
def get_messages(db:Session=Depends(get_db)):
    messages=db.execute(select(Message)).scalars().all()
    if messages is None:
            raise HTTPException(status_code=404, detail="Message not found")
    return messages

@app.post("/messages",response_model=CreateMessageResponse, status_code=201)
def create_message(message:MessageCreate,db:Session=Depends(get_db)):
    new_message=Message(
        recipient=message.recipient,
        content=message.content
    )
    db.add(new_message)
    db.commit()
    db.refresh(new_message)
    return new_message

Base.metadata.create_all(bind=engine)








@app.get("/")
def home():
    return {
        "message": "welcome to birthday messaging"
    }



from sqlalchemy.orm import mapped_column,Mapped,relationship
from sqlalchemy import String,ForeignKey
from sqlalchemy import ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

class Service(Base):
    __tablename__ = "services"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100))

    incidents: Mapped[list["Incident"]] = relationship(
        back_populates="service"
    )

class Incident(Base):
    __tablename__ = "incidents"

    id: Mapped[int] = mapped_column(primary_key=True)

    title: Mapped[str] = mapped_column(String(255))

    severity: Mapped[str] = mapped_column(String(50))

    service_id: Mapped[int] = mapped_column(
        ForeignKey("services.id")
    )


@app.get("/incidents", response_model=list[dict])
def get_incidents(db: Session = Depends(get_db)):
    incidents = db.execute(select(Incident)).scalars().all()
    if not incidents:
        raise HTTPException(status_code=404, detail="No incidents found")
    return incidents