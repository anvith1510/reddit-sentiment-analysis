#This code was written so that the reddit api calling can be skipped but after trying multiple time
#  I found out that the reddit api is blocking my ip, it can work for you so check this code too

import requests
import json

def fetch_reddit_posts(query="AI", limit=50):
    url = f"https://api.pushshift.io/reddit/search/submission/?q={query}&size={limit}"

    response = requests.get(url)

    if response.status_code != 200:
        print("Request failed:", response.status_code)
        return []

    try:
        data = response.json()
    except:
        print("Failed to parse JSON")
        return []

    posts = []

    for item in data.get("data", []):
        posts.append({
            "post_title": item.get("title", ""),
            "post_content": item.get("selftext", "")
        })

    return posts


if __name__ == "__main__":
    posts = fetch_reddit_posts()

    if posts:
        with open("ai_posts.json", "w", encoding="utf-8") as file:
            json.dump(posts, file, indent=2, ensure_ascii=False)
        print("Saved", len(posts), "posts")
    else:
        print("No data fetched")