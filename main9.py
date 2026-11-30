from sqlalchemy import String, ForeignKey, create_engine, select
from sqlalchemy.orm import (
    DeclarativeBase,
    Mapped,
    mapped_column,
    relationship,
    sessionmaker,
    selectinload,
)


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

    service: Mapped["Service"] = relationship(
        back_populates="incidents"
    )

# CREATE DATABASE TABLES
Base.metadata.create_all(bind=engine)


def create_sample_data():
    with SessionLocal() as db:

        # Check whether the service already exists
        service = db.scalar(
            select(Service).where(
                Service.name == "Email Delivery"
            )
        )

        # Create the service if it doesn't exist
        if service is None:
            service = Service(name="Email Delivery")
            db.add(service)
            db.flush()

        # Avoid creating duplicate incidents when rerunning
        existing_titles = {
            incident.title for incident in service.incidents
        }

        incident_data = [
            {
                "title": "Email delivery delayed",
                "severity": "medium"
            },
            {
                "title": "Email delivery failed",
                "severity": "high"
            }
        ]

        for data in incident_data:
            if data["title"] not in existing_titles:
                incident = Incident(
                    title=data["title"],
                    severity=data["severity"],
                    service=service
                )

                db.add(incident)

        db.commit()


create_sample_data()



def get_service_with_incidents():
    with SessionLocal() as db:

        service = db.scalar(
            select(Service)
            .options(selectinload(Service.incidents))
            .where(Service.name == "Email Delivery")
        )

        if service is None:
            print("Service not found")
            return

        print(f"Service: {service.name}")
        print("Incidents:")

        for incident in service.incidents:
            print(f"- {incident.title}")
            print(f"  Severity: {incident.severity}")



get_service_with_incidents()