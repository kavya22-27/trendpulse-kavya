import pandas as pd
import json
from utils.db import get_engine
from utils.logger import setup_logger
import logging

setup_logger()

def main():
    logging.info("Processing data...")

    with open("data/raw.json") as f:
        raw = json.load(f)

    df = pd.DataFrame(raw["data"])

    df["title"] = df["title"].fillna("").str.lower()
    df["score"] = pd.to_numeric(df["score"], errors="coerce").fillna(0)
    df["comments"] = pd.to_numeric(df["comments"], errors="coerce").fillna(0)

    df["engagement"] = df["score"] + df["comments"]

    engine = get_engine()
    df.to_sql("trends", engine, if_exists="replace", index=False)

    df.to_csv("data/clean.csv", index=False)

    logging.info("Saved to DB + CSV")

if __name__ == "__main__":
    main()