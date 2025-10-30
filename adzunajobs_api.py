import requests 
import os 
from utils.config import ADZUNA_APP_KEY, ADZUNA_APP_ID

def fetch_usajobs(keyword, location="remote", results_per_page = 5):
    if not ADZUNA_APP_ID or not ADZUNA_APP_KEY:
        raise RuntimeError(
            "Missing Adzuna ID and Key. Add them to .env file and config.py should load them"
        )
    
    headers = {
        "User-Agent" : "JobHuntAssistant/1.0"
    }
    params = {
    "app_id" : ADZUNA_APP_ID,
    "app_key" : ADZUNA_APP_KEY,
    "what" : keyword,
    "where" : location,
    "results_per_page" : results_per_page
    }

    url = "https://api.adzuna.com/v1/api/jobs/us/search/1"

    try:
        response = requests.get(url, headers=headers, params = params, timeout = 30)
    except requests.RequestException as e:
        print("Network error while hitting Adzuna:", e)
        return []

    if response.status_code != 200:
        print("Error fetching jobs:", response.status_code, response.test[:400])
        return []

    raw = response.json().get("results", [])
    jobs = []
    for j in raw:
        jobs.append({
            "title": j.get("title"),
            "company" : (j.get("company") or {}).get("display_name"),
            "location": (j.get("location") or {}).get("display_name"),
            "apply_url" : j.get("redirect_url"),
            "summary" :j.get("description"),
            "id": j.get("id"),
            "created" : j.get("created"),
            "salary_min" : j.get("salary_min"),
            "salary_max": j.get("salary_max"),
        })
    return jobs


if __name__ == '__main__':
    jobs = fetch_usajobs("business analyst", location = "New York", results_per_page=10)
    for job in jobs:
        title = job.get("title")
        company = job.get("company")
        print(f"{title} at {company}")

