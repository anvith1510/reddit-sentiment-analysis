# This was the code which was running earlier, the code logiv is perfect and everything was fine until my ip got blocked
# import praw
# import json

# # Initialize Reddit API (read-only)
# reddit = praw.Reddit(
#     client_id='IQOtiGT21jlsk_fDUxIgRQ',
#     client_secret='NP_2PTjqhWJZlcxL94n-47ZM3JlUzw',
#     user_agent='my-data-pipeline-app'
# )

# # Search Reddit for posts mentioning "AI" or "artificial"
# query = "AI"  # Use a broader term to get more results
# posts_data = []
# post_limit = 100  # We want to fetch at least 50-100 posts

# # Active subreddits related to AI
# subreddits = ['MachineLearning', 'artificial', 'technology', 'datascience', 'tech']

# # Iterate over the subreddits
# for subreddit_name in subreddits:
#     print(f"Searching in subreddit: {subreddit_name}")
#     try:
#         # Using a smaller limit here to avoid overwhelming the API (10 per subreddit)
#         for submission in reddit.subreddit(subreddit_name).search(query, sort='new', limit=10):
#             posts_data.append({
#                 "post_title": submission.title,
#                 "post_content": submission.selftext if submission.selftext else "No content available"  # Content of the post (selftext)
#             })

#             # Stop once we have at least 50 posts
#             if len(posts_data) >= post_limit:
#                 break

#         # Stop the outer loop once we have at least 50 posts
#         if len(posts_data) >= post_limit:
#             break
#     except Exception as e:
#         print(f"Error in subreddit {subreddit_name}: {e}")

# # Save to JSON file
# with open("ai_posts.json", "w", encoding="utf-8") as f:
#     json.dump(posts_data, f, indent=2, ensure_ascii=False)

# print(f"✅ Saved {len(posts_data)} posts to 'ai_posts.json'") 
