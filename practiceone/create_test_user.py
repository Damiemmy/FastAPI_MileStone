
from app.database import SessionLocal
from app.models import User
from app.security import hash_password

db = SessionLocal()

try:
    user = User(
        email="damisa@example.com",
        hashed_password=hash_password("Damisa@123"),
        role="admin"
    )

    db.add(user)
    db.commit()

    print("Test user created successfully!")

except Exception as e:
    db.rollback()
    print("Error:", e)

finally:
    db.close()
