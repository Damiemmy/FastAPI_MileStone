from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.incident import (
    IncidentCreate,
    IncidentResponse
)
from app.services.incident_service import (
    create_incident,
    get_incidents
)

router = APIRouter(
    prefix="/incidents",
    tags=["Incidents"]
)


@router.post("/", response_model=IncidentResponse)
def create(
    data: IncidentCreate,
    db: Session = Depends(get_db)
):
    return create_incident(db, data)


@router.get("/", response_model=list[IncidentResponse])
def list_all(db: Session = Depends(get_db)):
    return get_incidents(db)