# Handling Token via Authentication

# Token is sent to Header not in json becz of security reasons
from fastapi import FastAPI, Depends, Header, HTTPException

app = FastAPI()

def verify_token(token: str = Header(None)):
    if token != "mysecrettoken":
        raise HTTPException(
            status_code=401,
            detail="Unauthorized"
        )
    return {
        "user": "Authorized User"
    }

@app.get("/secure-data")
def secure_data(user = Depends(verify_token)):
    return {
        "message": "Secure Data Accessed",
        "user": user
    }