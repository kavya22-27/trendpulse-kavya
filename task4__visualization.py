import pandas as pd
import matplotlib.pyplot as plt

def main():
    df = pd.read_csv("data/analyzed.csv")

    top = df.sort_values(by="engagement", ascending=False).head(10)

    plt.barh(top["title"], top["engagement"])
    plt.gca().invert_yaxis()
    plt.title("Top Trends")
    plt.show()

if __name__ == "__main__":
    main()