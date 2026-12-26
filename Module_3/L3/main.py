# CRUD with database - Real Backend

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base, Session
from sqlalchemy import Column, Integer, String

from fastapi import FastAPI, Depends, HTTPException

app = FastAPI()

DATABASE_URL = "sqlite:///./test.db"

engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False}
)

sessionLocal = sessionmaker(bind=engine)

Base = declarative_base()

class Todo(Base):
    __tablename__ = "todos"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String)
    completed = Column(String)

Base.metadata.create_all(bind=engine)

def get_db():
    db = sessionLocal()
    try:
        yield db
    finally:
        db.close()

# Create API
@app.post("/todos/")
def create_todo(title : str, db : Session = Depends(get_db)):
    todo = Todo(title = title, completed = "false")
    db.add(todo)
    db.commit()
    db.refresh(todo)
    return{
        "message": "Todo created successfully",
        "data" : todo
    }

# Read ALL data
@app.get("/todos/")
def read_todos(db : Session = Depends(get_db)):
    todos = db.query(Todo).all()
    return{
        "Total" : len(todos),
        "data" : todos
    }

# Read Single Data
@app.get("/todos/{todos_id}")
def read_todo(todo_id : int, db : Session = Depends(get_db)):
    todo = db.query(Todo).filter(Todo.id == todo_id).first()

    if not todo:
        raise HTTPException(status_code=404, detail="Todo not found")
    return todo


# Update Data
@app.put("/todos/{todo_id}")
def update_todo(todo_id : int, title : str, db : Session = Depends(get_db)):
    todo = db.query(Todo).filter(Todo.id == todo_id).first()

    if not todo:
        raise HTTPException(status_code=404, detail="Todo not found")

    todo.title = title # type:ignore
    db.commit()
    db.refresh(todo)

    return{
        "message" : "Todo Upadted Sucessfully",
        "data" : todo
    }

# Delete Data
@app.delete("/todos/{todo_id}")
def delete_todo(todo_id : int, db : Session = Depends(get_db)):
    todo = db.query(Todo).filter(Todo.id == todo_id).first()

    if not todo:
        raise HTTPException(status_code=404, detail="Todo not found")
    
    db.delete(todo)
    db.commit()

    return{
        "message" : "Todo deleted successfully"
    }