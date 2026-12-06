from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy import text
from sqlalchemy.orm import Session

from app.database import Base, engine, get_db
from app.models import Service

from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models import User
from app.security import verify_password, create_access_token
from app.auth import get_current_user

from app.permissions import require_roles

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


@app.post("/token")
def login(
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db)
):
    user = db.scalar(
        select(User).where(
            User.email == form_data.username
        )
    )

    if user is None or not verify_password(
        form_data.password,
        user.hashed_password
    ):
        raise HTTPException(
            status_code=401,
            detail="Incorrect email or password"
        )

    access_token = create_access_token(user.id)

    return {
        "access_token": access_token,
        "token_type": "bearer"
    }




@app.get("/me")
def read_current_user(
    current_user: User = Depends(get_current_user)
):
    return {
        "id": current_user.id,
        "email": current_user.email,
        "role": current_user.role
    }



@app.get("/admin/dashboard")
def admin_dashboard(
    user: User = Depends(require_roles("admin"))
):
    return {
        "message": "Welcome to the admin dashboard",
        "user": user.email
    }


@app.post("/incidents")
def create_incident(
    user: User = Depends(
        require_roles("admin", "operator")
    )
):
    return {
        "message": "Incident created successfully",
        "created_by": user.email
    }


@app.get("/incidents")
def get_incidents(
    user: User = Depends(
        require_roles("admin", "operator", "viewer")
    )
):
    return {
        "message": "Incidents retrieved successfully",
        "accessed_by": user.email
    }