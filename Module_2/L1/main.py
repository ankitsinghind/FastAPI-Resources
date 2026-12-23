# Response Models - To define what should be shown to client and what should be hidden.
# Used for Hiding sensitive info like password, token or key

# {
#     "name" : "Ankit",
#     "age" : 20,
#     "password" : "abc123"
# }

from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class User(BaseModel):
    name:str
    age:int
    password:str

class User_Response(BaseModel):
    name:str
    age:int

@app.get("/", response_model=User_Response)
def get_user():
    return{
        "name" : "Ankit",
        "age" : 20,
        "password" : "abc123"
    }