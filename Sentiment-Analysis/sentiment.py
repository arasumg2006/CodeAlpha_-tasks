import csv
import pandas as pd
import matplotlib.pyplot as plt
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

# each line is: review <tab> label (1 = positive, 0 = negative)
df = pd.read_csv("amazon_reviews.txt", sep="\t", names=["review", "label"],
                 quoting=csv.QUOTE_NONE)
print("Total reviews:", len(df))

analyzer = SentimentIntensityAnalyzer()

def get_score(text):
    return analyzer.polarity_scores(text)["compound"]

def get_sentiment(score):
    if score >= 0.05:
        return "positive"
    elif score <= -0.05:
        return "negative"
    return "neutral"

df["score"] = df["review"].apply(get_score)
df["sentiment"] = df["score"].apply(get_sentiment)

counts = df["sentiment"].value_counts()
print(counts)

plt.bar(counts.index, counts.values)
plt.title("Sentiment of Amazon reviews")
plt.ylabel("Number of reviews")
plt.savefig("charts/sentiment_count.png")
plt.close()

# check how correct VADER is, using the real labels
actual = df["label"].map({1: "positive", 0: "negative"})
print("Accuracy (neutral counted as wrong):", round((actual == df["sentiment"]).mean() * 100, 1))

not_neutral = df["sentiment"] != "neutral"
acc = (actual[not_neutral] == df["sentiment"][not_neutral]).mean()
print("Accuracy without neutral:", round(acc * 100, 1))

print("\nSome mistakes:")
wrong = df[not_neutral & (actual != df["sentiment"])]
for text in wrong["review"].head(5):
    print("-", text)

df.to_csv("results.csv", index=False)
