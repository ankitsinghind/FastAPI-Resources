#For Projects keep seperate config.py file and add it to .gitignore file to avoid pushing sensitive data to github.

import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    SECRET_KEY: str = os.getenv("SECRET_KEY") # type: ignore
    DB_URL: str = os.getenv("DB_URL") # type: ignore
    origin: str = os.getenv("ORIGIN", "")