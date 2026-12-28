# Authentication Basics - Which user is login?, Is the user valid?
# To Verify User- to verify user's token(jwt)
# pip install "python-jose[cryptography]"

#JWT - JSON Web Token. It is a token generated on login. It contains user unique infomation.

# Parts of Token - HEADER, PAYLOAD, SIGNATURE

from fastapi import FastAPI, Depends, HTTPException, Header
from jose import jwt # jose is JS object signature and encryption library. It is used to create and verify JWT tokens.
from datetime import datetime, timedelta

app =FastAPI()

SECRET_KEY = "mysecret"

ALGORITHM = "HS256" # Encryption type algogrithm. Others: HS512, RS256, ES256

def create_token(data: dict):
    to_encode = data.copy()
    expire = datetime.utcnow() + timedelta(minutes=30) # Token will expire in 30 minutes

    to_encode.update(
        {"exp": expire}
    ) # Add expiration time to the token by adding to payload

    token = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM) # Encode the token
    return token

@app.post("/login")
def login(username: str, password: str):
    # In real application, you will verify the username and password from database
    if username != "admin" and password != "1234":
        raise HTTPException(
            status_code=401,
            detail="Invalid username or password"
        )
    token = create_token({"sub": username}) # Create token with username as subject
    return {
        "access_token": token
    }

# Token Verify

def verify_token(token: str = Header(None)):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM]) # Decode the token
        return payload
    except:
        raise HTTPException(
            status_code=401,
            detail="Invalid or expired Token"
        )

# If valid user then accessed to dashboard/route thus it's a secure route
#Protected route
@app.get("/dashboard")
def dashboard(user = Depends(verify_token)):
    return {
        "message": "Dashboard accessed successfully",
        "user": user
    }