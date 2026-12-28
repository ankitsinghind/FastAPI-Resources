# OAuth2 + JWT + password hashing - This is used in real production authentication

# Pasword Hashing - It is used to store password in database in hashed format. It is not recommended to store password in plain text format in database to avoid leakage of password in case of database breach.

# pip install "python-jose[cryptography]" "passlib[bcrypt]" "python-multipart"

from fastapi import FastAPI, Depends, HTTPException
from jose import JWTError, jwt
from datetime import datetime, timedelta, timezone
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from passlib.context import CryptContext

app =FastAPI()

#JWT Configuration
SECRET_KEY = "mysecret"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30

#Password Hashing Setup
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

#OAuth Setup
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="login")

#Dummy user Database
dummy_users_db = {
    "admin": {
        "username": "admin",
        "hashed_password": pwd_context.hash("1234")
    }
}



#Hash password
def hash_password(password: str):
    return pwd_context.hash(password)

# Verify password
def verify_password(plain_password, hashed_password):
    return pwd_context.verify(plain_password, hashed_password)

#Create Token
def create_token(data: dict):
    to_encode = data.copy()
    expire = datetime.now(timezone.utc) + timedelta(minutes=30) # Token will expire in 30 minutes

    to_encode.update(
        {"exp": expire}
    ) # Add expiration time to the token by adding to payload

    token = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM) # Encode the token
    return token

#Login API(OAUTH2 Form)
@app.post("/login")
def login(form_data: OAuth2PasswordRequestForm = Depends()):
    user = dummy_users_db.get(form_data.username)
    if not user or not verify_password(form_data.password, user["hashed_password"]):
        raise HTTPException(
            status_code=401,
            detail="Invalid username or password"
        )
    access_token = create_token({"sub": form_data.username}) # Create token with username as subject
    return {
        "access_token": access_token,
        "token_type": "bearer"
    }


# Token Verify
def verify_token(token: str = Depends(oauth2_scheme)):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM]) # Decode the token
        username = payload.get("sub") # Get the username from the token
        if not isinstance(username, str):
            raise HTTPException(
                status_code=401,
                detail="Invalid token"
            )
        return username
    except JWTError:
        raise HTTPException(
            status_code=401,
            detail="Invalid token"
        )

# If valid user then accessed to dashboard/route thus it's a secure route
#Protected route
@app.get("/dashboard")
def dashboard(username: str = Depends(verify_token)):
    return {
        "message": "Welcome to the dashboard",
        "user": username
    }