@app.get("/profile")
def get_profile(user: dict = Depends(get_current_user)):
    return {
        "message": "Welcome to your profile",
        "user": user
    }