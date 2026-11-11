
from fastapi import FastAPI, Depends, HTTPException

app = FastAPI()


def get_current_user():
    user = {
        "id": 1,
        "username": "damisa",
        "is_authenticated": True
    }

    if not user["is_authenticated"]:
        raise HTTPException(
            status_code=401,
            detail="Authentication required"
        )

    return user

@app.get("/profile")
def get_profile(user: dict = Depends(get_current_user)):
    return {
        "message": "Welcome to your profile",
        "user": user
    }
