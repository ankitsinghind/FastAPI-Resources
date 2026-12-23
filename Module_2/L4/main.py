# Dependency Injection - A class receives the objects it depends on from an external source rather than creating them itself, making applications more flexible, testable, and easier to maintain. MAKING REUSABLE LOGIC, REDUCES CODE DUPLICATION.

from fastapi import FastAPI, Depends

app = FastAPI()

# def common_logic():
#     return {
#         "message": "Common Logic Executed"
#     }

# @app.get("/home")
# def home(data = Depends(common_logic)):
#     return data

def current_user():
    return {
        "name": "Ankit",
        "user_id": "ankitsinghind",
        "role": "Admin",
        "email": "ankitoct03@gmail.com"

    }

@app.get("/profile")
def profile(user = Depends(current_user)):
    return user

@app.get("/dashboard")
def dashboard(user = Depends(current_user)):
    return user