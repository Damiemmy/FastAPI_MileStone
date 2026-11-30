from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy import text
from sqlalchemy.orm import Session

from app.database import Base, engine, get_db
from app.models import Service

app = FastAPI()

# Learning exercise only.
# We'll replace this with Alembic migrations.
Base.metadata.create_all(bind=engine)


@app.get("/health")
def health_check(db: Session = Depends(get_db)):
    db.execute(text("SELECT 1"))

    return {
        "status": "healthy",
        "database": "connected"
    }


@app.post("/services", status_code=201)
def create_service(
    name: str,
    db: Session = Depends(get_db)
):
    service = Service(name=name)

    try:
        db.add(service)
        db.commit()
        db.refresh(service)

        return {
            "id": service.id,
            "name": service.name,
            "status": service.status
        }

    except Exception:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail="Could not create service"
        )


@app.get("/services")
def get_services(db: Session = Depends(get_db)):
    return db.query(Service).all()