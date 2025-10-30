import os
from pathlib import Path
import logging 


logging.basicConfig(level=logging.INFO, format='[%(asctime)s]: %(message)s:')

list_of_files = [
    "agents/__init__.py",
    "agents/jd_analyst.py",
    "agents/resume_cl_agent.py",
    "agents/messaging_agent.py",
    "data/__init__.py",
    "data/sample_resume.txt",
    "data/applications_log.csv",
    "data/cover_letters/.gitkeep",
    "utils/__init__.py",
    "utils/config.py",
    "utils/tracking.py",
    "usajobs_api.py",
    "streamlit_app.py",
    "requirements.txt",
    "README.md",
    ".env.example",
    ".gitignore"
]

for filepath in list_of_files:
    filepath = Path(filepath)
    filedir, filename = os.path.split(filepath)

    if filedir != "":
        os.makedirs(filedir, exist_ok = True)
        logging.info(f"Craeting directory : {filedir}")
    
    if not os.path.exists(filepath):
        with open(filepath, "w") as f:
            pass
        logging.info(f"Creating empty file : {filepath}")
    else:
        logging.info(f"File already exists : {filepath}")