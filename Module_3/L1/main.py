# SQLite -  saves data as file as .db
#SQLite3 Editor Extention

import sqlite3

from fastapi import FastAPI
app = FastAPI()

conn = sqlite3.connect("test.db", check_same_thread=False)  # Create a database file named test.db

cursor = conn.cursor()  # Create a cursor object to interact with the database

cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY,
    title TEXT,
    completed TEXT
    )
""")  # Create a table named 'users' if it doesn't already exist

conn.commit()  # Commit/saves the changes to the database

@app.get("/home")
def home():
    return {"message": "SQLite connected successfully"}