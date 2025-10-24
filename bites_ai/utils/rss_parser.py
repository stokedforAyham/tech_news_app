"""
rss_parser.py

Contains utility functions for parsing RSS feeds into structured data.
Abstracts RSS parsing logic (using feedparser) to provide a consistent
format for storing articles in the database.

Usage:
    from utils.rss_parser import parse_feed
    articles = parse_feed(rss_url)
"""


import feedparser
from datetime import datetime

def parse_feed(feed_url):
    """
    Parse an RSS feed URL into a list of structured entries.
    
    Args:
        feed_url (str): The URL of the RSS feed to parse.

    Returns:
        list[dict]: A list of article metadata dictionaries, each containing:
            - source_name (str)
            - source_rss_url (str)
            - source_article_url (str)
            - title (str)
            - description (str)
            - published_date (datetime)

    Notes:
        Entries without both a title and URL are skipped.
        If no published date is available, the current UTC time is used.
    """

    feed = feedparser.parse(feed_url)
    results = []

    for entry in feed.entries:
        title = entry.get('title', '')
        description = entry.get('description', '')
        link = entry.get('link', '')
        published_parsed = entry.get('published_parsed')

        if not title or not link:
            continue

        if published_parsed:
            published_date = datetime(*published_parsed[:6])
        else:
            published_date = datetime.utcnow()

        results.append({
            'source_name': feed.feed.get('title', 'Unknown Source'),
            'source_rss_url': feed_url,
            'source_article_url': link,
            'title': title,
            'description': description,
            'published_date': published_date,
        })

    return results
