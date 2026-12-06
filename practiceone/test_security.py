
import jwt

from app.security import (
    hash_password,
    verify_password,
    create_access_token,
    SECRET_KEY,
    ALGORITHM
)


# TEST 1: Password hashing
password = "Damisa@123"

hashed_password = hash_password(password)

print("\n--- PASSWORD HASHING ---")
print("Original password:", password)
print("Hashed password:", hashed_password)
print("Are they different?", password != hashed_password)


# TEST 2: Password verification
print("\n--- PASSWORD VERIFICATION ---")

correct_password = verify_password(
    password,
    hashed_password
)

wrong_password = verify_password(
    "wrongpassword",
    hashed_password
)

print("Correct password:", correct_password)
print("Wrong password:", wrong_password)


# TEST 3: JWT token creation
print("\n--- JWT TOKEN CREATION ---")

user_id = 1

token = create_access_token(user_id)

print("Generated token:", token)


# TEST 4: JWT token decoding
print("\n--- JWT TOKEN DECODING ---")

decoded_token = jwt.decode(
    token,
    SECRET_KEY,
    algorithms=[ALGORITHM]
)

print("Decoded payload:", decoded_token)
print("User ID:", decoded_token["sub"])
print("Expiration:", decoded_token["exp"])
