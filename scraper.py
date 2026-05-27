import requests
import pandas as pd
import time


def scrape_remoteok():
    url = "https://remoteok.com/api"

    headers = {
        "User-Agent": "Mozilla/5.0"
    }

    response = requests.get(url, headers=headers)

    if response.status_code != 200:
        print("Greška:", response.status_code)
        return []

    data = response.json()

    jobs = []

    for item in data[1:]:
        job = {
            "title": item.get("position"),
            "company": item.get("company"),
            "location": item.get("location"),
            "tags": ", ".join(item.get("tags", [])),
            "salary_min": item.get("salary_min"),
            "salary_max": item.get("salary_max"),
            "description": item.get("description"),
            "url": item.get("url")
        }

        jobs.append(job)

    return jobs


def save_jobs(jobs):
    df = pd.DataFrame(jobs)
    df.to_csv("remoteok_jobs.csv", index=False, encoding="utf-8")
    print(f"Spremljeno oglasa: {len(df)}")


if __name__ == "__main__":
    jobs = scrape_remoteok()
    time.sleep(1)
    save_jobs(jobs)