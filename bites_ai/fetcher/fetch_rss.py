"""
fetch_rss.py

Main orchestration script for fetching articles from RSS feeds
and saving them to Firestore. This module:

- Loads a list of RSS feed URLs.
- Uses the rss_parser utility to parse feed entries.
- Enriches entries with metadata (timestamps, default fields).
- Writes the results to the Firestore 'news_items' collection.

Designed to be run as a scheduled task (e.g. daily cron job)
to keep the database populated with fresh article metadata.

Usage:
    python fetch_rss.py
"""

from bites_ai.utils.firestore_client import get_firestore_client
from bites_ai.utils.rss_parser import parse_feed
from bites_ai.utils.metrics import rss_articles_fetched, rss_articles_skipped
from bites_ai.models import RSSItem
from bites_ai.utils.logging_utils import get_logger
from bites_ai.utils.monitoring import push_metrics
from datetime import datetime
from pydantic import ValidationError
import os

SERVICE_ACCOUNT_FILE = os.environ.get('FIREBASE_CREDENTIALS', 'bites-ai-firebase.json')
COLLECTION_NAME = 'news_items'

RSS_FEEDS = [
    "https://techcrunch.com/feed/",
    "https://blogs.nvidia.com/feed/",
    "https://venturebeat.com/feed/",
    "https://arstechnica.com/tag/artificial-intelligence/feed/",
    "https://www.wired.com/feed/",
    "https://www.theverge.com/rss/index.xml",
    "https://www.microsoft.com/en-us/research/feed/"
]

logger = get_logger(__name__)

def main():
    """
    Fetch articles from RSS feeds and save them to Firestore.
    
    Each article is enriched with additional metadata fields:
        - fetched_at (datetime)
        - ai_summary (None)
        - full_articl_text (None)
        - image_prompt (None)
        - generated_image_url (None)
        - expiry_date (None)
        - is active (bool)
    
    Returns:
        None
    """
    logger.info(f"Starting RSS fetch for {len(RSS_FEEDS)} feeds.")
    db = get_firestore_client(SERVICE_ACCOUNT_FILE)
    
    for feed_url in RSS_FEEDS:
        logger.info(f"Fetching: {feed_url}")
        try:
            articles = parse_feed(feed_url)
            for item in articles:
                try:
                    rss_item = RSSItem(**item)
                    doc_id = str(rss_item.source_article_url).replace('/', '_').replace(':', '_')
                    db.collection(COLLECTION_NAME).document(doc_id).set(
                        rss_item.model_dump(mode="json")
                    )
                    logger.info(f"Added/Updated: {rss_item.title}")
                    rss_articles_fetched.inc()
                
                except ValidationError as e:
                    logger.warning(f"⚠ Skipping invalid item from {feed_url}: {e}")
                    rss_articles_skipped.inc()
                    continue
                
        except Exception as e:
            logger.error(f"Error processing {feed_url}: {e}", exc_info=True)

    logger.info("RSS fetch job completed.")
    push_metrics("fetch")

if __name__ == "__main__":
    main()
