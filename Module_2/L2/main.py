# Status Code and Responses - Custom Responses and Basic Error handling

# 200 - Ran Sucessfully
# 201 - Data Create
# 400 - Bad Request
# 404 - Data Not Found
# 500 - Server Error

from fastapi import FastAPI, status, HTTPException
#HTTPException is a built in class of fastapi to make exceptions

app = FastAPI()

@app.post("/create_user", status_code=status.HTTP_201_CREATED)
def create_user():
    return{
        "message" : "User Created"
    }

@app.get("/users")
def get_users():
    return{
        "status" : "success",
        "message" : "user fetched",
        "data":{
            "name":"Ankit",
            "age": 20
        }
    }

@app.get("/users/{user_id}")
def get_user(user_id:int):
    if user_id !=1:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )
    return{
        "id": 1,
        "name":"Ankit"
    }