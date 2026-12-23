# Exception Handling - Custom Errors, Global error handler

from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import JSONResponse

app = FastAPI()

class User_Not_Found_Exception(Exception):

    def __init__(self,name:str):
        self.name = name

#Global Error Handler
@app.exception_handler(User_Not_Found_Exception)
def user_not_found_handler(request:Request, exp:User_Not_Found_Exception):
    return JSONResponse(
        status_code=404,
        content={
            "status":"error",
            "message":f"User {exp.name} not found"
        }
    )

@app.get("/users/{name}")
def get_user(name:str):
    if name!="ankit":
        raise User_Not_Found_Exception(name)
    return{
        "name":name
    }