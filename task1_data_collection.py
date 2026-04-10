import requests
import json
from datetime import datetime
from utils.logger import setup_logger
import logging

setup_logger()

URL = "https://www.reddit.com/r/technology/top.json?limit=50"
HEADERS = {"User-Agent": "trendpulse-app"}

def main():
    logging.info("Fetching data...")

    res = requests.get(URL, headers=HEADERS)
    data = res.json()

    posts = []
    for item in data["data"]["children"]:
        p = item["data"]
        posts.append({
            "title": p.get("title"),
            "score": p.get("score"),
            "comments": p.get("num_comments"),
            "created": p.get("created_utc")
        })

    with open("data/raw.json", "w") as f:
        json.dump({"data": posts, "time": str(datetime.now())}, f, indent=2)

    logging.info("Data saved to data/raw.json")

if __name__ == "__main__":
    main()