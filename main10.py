from fastapi import FastAPI,HTTPException,Depends
from main8 import Incident
from sqlalchemy import create_engine,String,ForeignKey,select
from pydantic import BaseModel,EmailStr,Field, ConfigDict
from sqlalchemy.orm import (
    relationship,
    Mapped,
    mapped_column,
    DeclarativeBase,
    sessionmaker,
    Session,
   

)

app=FastAPI()

DATABASE_URL="sqlite:///./birthday.db"

engine=create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread":False}
)

SessionLocal=sessionmaker(
    bind=engine,
    autocommit=False,
    autoflush=False
)


class Base(DeclarativeBase):
    pass

class Service(Base):
    __tablename__="services"
    id: Mapped[int]=mapped_column(primary_key=True)
    name: Mapped[str]=mapped_column(String(225))
    incidents:Mapped[list["Incident"]]=relationship(
        back_populates="service"
    )

class Incident(Base):
    __tablename__="incidents"

    id: Mapped[int]=mapped_column(primary_key=True)
    title: Mapped[str]=mapped_column(String(255))
    severity: Mapped[str] = mapped_column(String(50))
    service_id: Mapped[int]=mapped_column(
        ForeignKey("services.id")
    )
    service: Mapped["Service"]=relationship(
        back_populates="incidents"
    )


def get_db():
    db=SessionLocal()
    try:
        yield db
    finally:
        db.close()

from pydantic import BaseModel, ConfigDict


class IncidentResponse(BaseModel):
    id: int
    title: str
    severity: str

    model_config = ConfigDict(from_attributes=True)


class GetServiceResponse(BaseModel):
    id: int
    name: str
    incidents: list[IncidentResponse]

    model_config = ConfigDict(from_attributes=True)


# @app.get("/services",response_model=GetServiceResponse)
# def get_services(db:Session=Depends(get_db)):
#     services=db.execute(select(Service)).scalars().all()
#     if services is None:
#             raise HTTPException(status_code=404, detail="Message not found")
#     return services
    

from sqlalchemy.orm import selectinload


@app.get("/services", response_model=list[GetServiceResponse])
def get_services(db: Session = Depends(get_db)):

    services = db.scalars(
        select(Service).options(
            selectinload(Service.incidents)
        )
    ).all()

    return services
Base.metadata.create_all(bind=engine)


