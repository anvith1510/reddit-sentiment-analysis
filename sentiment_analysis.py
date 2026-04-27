import json
from textblob import TextBlob

def get_sentiment(text):
    polarity = TextBlob(text).sentiment.polarity

    if polarity > 0:
        return "positive"
    elif polarity < 0:
        return "negative"
    else:
        return "neutral"


def analyze(file_path="ai_posts.json"):
    with open(file_path, "r", encoding="utf-8") as file:
        posts = json.load(file)

    positive = 0
    negative = 0
    neutral = 0

    for post in posts:
        text = post.get("post_content") or post.get("post_title", "")
        sentiment = get_sentiment(text)

        post["sentiment"] = sentiment

        if sentiment == "positive":
            positive += 1
        elif sentiment == "negative":
            negative += 1
        else:
            neutral += 1

    total = len(posts)

    if total > 0:
        print("Positive:", positive, f"({(positive/total)*100:.2f}%)")
        print("Negative:", negative, f"({(negative/total)*100:.2f}%)")
        print("Neutral:", neutral, f"({(neutral/total)*100:.2f}%)")
    else:
        print("No posts found")

    with open("ai_posts_with_sentiment.json", "w", encoding="utf-8") as file:
        json.dump(posts, file, indent=2, ensure_ascii=False)


if __name__ == "__main__":
    analyze()

import matplotlib.pyplot as plt

labels = ['Positive', 'Negative', 'Neutral']
values = [positive, negative, neutral]

plt.bar(labels, values)
plt.title("Sentiment Distribution")
plt.xlabel("Sentiment")
plt.ylabel("Count")
plt.show()