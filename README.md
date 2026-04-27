# Reddit Sentiment Analysis

This project analyzes sentiment of Reddit posts related to Artificial Intelligence.

## Features
- Fetches Reddit posts (offline supported)
- Performs sentiment analysis using TextBlob
- Outputs results in JSON format

## Files
- fetch_reddit.py – fetches posts
- aireddit.py – API-based version (PRAW)
- sentiment_analysis.py – sentiment logic
- ai_posts.json – input data
- ai_posts_with_sentiment.json – output data

## How to Run

pip install requests textblob  
python -m textblob.download_corpora  

python fetch_reddit.py  
python sentiment_analysis.py  

## Note
Due to API restrictions, offline data is used for consistent execution.
## Output
The script prints sentiment distribution and visualizes it using a bar chart.