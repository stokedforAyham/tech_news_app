"""
scrape_articles.py

Extracts full article text from Firestore documents that have RSS metadata
but no `full_article_text`. Uses the `scrape_article_text()` utility
to fetch and parse article bodies.

Failed extractions are marked using the `scrape_failed` flag.
"""

import os
from datetime import datetime
from pydantic import ValidationError

from bites_ai.utils.firestore_client import get_firestore_client
from bites_ai.utils.metrics import articles_scraped, articles_scrape_failed
from bites_ai.utils.text_extractor import scrape_article_text
from bites_ai.utils.monitoring import push_metrics
from bites_ai.models import RSSItem
from bites_ai.utils.logging_utils import get_logger


SERVICE_ACCOUNT_FILE = os.environ.get("FIREBASE_CREDENTIALS", "bites-ai-firebase.json")
COLLECTION_NAME = "news_items"

logger = get_logger(__name__)


def merge_scraped_text(existing: dict, text: str) -> dict:
    """
    Merge scraped content into existing document safely.

    Args:
        existing (dict): Current Firestore document
        text (str): Clean article body

    Returns:
        dict: Updated document with scraping fields merged in
    """
    updated = existing.copy()
    updated["full_article_text"] = text
    updated["scraped_at"] = datetime.utcnow().isoformat()
    updated["scrape_failed"] = False
    return updated


def main():
    """
    Scrape and store full article text for all documents missing it.

    For each eligible document:
    - Validates base structure using RSSItem
    - Calls `scrape_article_text()` to extract body content
    - Stores content and metadata in Firestore
    - Marks failures with `scrape_failed = True`
    """
    logger.info("Starting article scraping process.")
    db = get_firestore_client(SERVICE_ACCOUNT_FILE)

    docs = db.collection(COLLECTION_NAME).where("full_article_text", "==", None).stream()
    total, success = 0, 0

    for doc in docs:
        total += 1
        data = doc.to_dict()
        url = data.get("source_article_url")

        try:
            article = RSSItem(**data)  # Validate structure
        except ValidationError as e:
            logger.warning(f"⚠ Skipping invalid doc ({url}): {e}")
            continue

        logger.info(f"Scraping: {url}")
        body = scrape_article_text(str(article.source_article_url))

        if body:
            merged = merge_scraped_text(data, body)
            doc.reference.set(merged)
            logger.info("✓ Scraped successfully")
            articles_scraped.inc()
            success += 1
        else:
            doc.reference.update({
                "scrape_failed": True,
                "scraped_at": datetime.utcnow()
            })
            logger.warning("✗ Scrape failed")
            articles_scrape_failed.inc()

    logger.info(f"Scraping complete. {success}/{total} succeeded.")
    push_metrics("scrape")


if __name__ == "__main__":
    main()
