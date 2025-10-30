# env_check.py
from dotenv import load_dotenv, find_dotenv
import os, pathlib

print("CWD:", pathlib.Path().resolve())
dotenv_path = find_dotenv()
print(".env found at:", dotenv_path if dotenv_path else "NOT FOUND")
load_dotenv(dotenv_path)

print("ADZUNA_APP_ID:", os.getenv("ADZUNA_APP_ID"))
print("ADZUNA_APP_KEY:", os.getenv("ADZUNA_APP_KEY"))
