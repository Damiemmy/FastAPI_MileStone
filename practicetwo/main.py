from fastapi import FastAPI

from app.routers import incidents

app = FastAPI(title="Command Center API")

app.include_router(incidents.router)


@app.get("/health")
def health_check():
    return {"status": "healthy"}