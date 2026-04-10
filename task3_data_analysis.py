import pandas as pd
import nltk
from utils.db import get_engine
from nltk.sentiment import SentimentIntensityAnalyzer
import os

nltk.download("vader_lexicon")

def main():
    print("Analyzing...")

    engine = get_engine()
    df = pd.read_sql("SELECT * FROM trends", engine)

    sia = SentimentIntensityAnalyzer()

    df["sentiment"] = df["title"].astype(str).apply(
        lambda x: sia.polarity_scores(x)["compound"]
    )

    os.makedirs("data", exist_ok=True)
    df.to_csv("data/analyzed.csv", index=False)

    print("Analysis done")
    print("Saved file to data/analyzed.csv")

if __name__ == "__main__":
    main()