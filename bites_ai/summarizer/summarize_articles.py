"""
summarize_articles.py

Generates concise AI summaries for articles that have been scraped
but are not yet summarized. Skips documents that failed previous attempts.
"""

import os
import time
from datetime import datetime
from pydantic import ValidationError
from firebase_admin import firestore

from bites_ai.utils.firestore_client import get_firestore_client
from bites_ai.utils.metrics import summaries_generated, summaries_failed
from bites_ai.utils.llm_client import generate_summary
from bites_ai.models import ScrapedArticle
from bites_ai.utils.logging_utils import get_logger
from bites_ai.utils.monitoring import push_metrics


SERVICE_ACCOUNT_FILE = os.environ.get("FIREBASE_CREDENTIALS", "bites-ai-firebase.json")
COLLECTION_NAME = "news_items"
DELAY_AFTER_RATE_LIMIT = 15  # seconds

logger = get_logger(__name__)


def main():
    """
    Summarize articles with full text but no summary.

    - Validates document structure using ScrapedArticle
    - Calls LLM summarizer
    - Updates Firestore with summary and metadata
    - Handles rate limits and API errors
    """
    db = get_firestore_client(SERVICE_ACCOUNT_FILE)

    try:
        docs = list(
            db.collection(COLLECTION_NAME)
              .where("ai_summary", "==", None)
              .where("full_article_text", "!=", None)
              .stream()
        )
    except Exception as e:
        logger.error(f"⚠ Firestore query failed: {e}", exc_info=True)
        return

    total, success, failed = len(docs), 0, 0
    logger.info(f"Found {total} documents to summarize.")

    for doc in docs:
        data = doc.to_dict()
        url = data.get("source_article_url")

        if data.get("summarization_failed"):
            logger.info(f"Skipping previously failed article: {url}")
            continue

        try:
            article = ScrapedArticle(**data)
        except ValidationError as e:
            logger.warning(f"⚠ Skipping invalid doc ({url}): {e}")
            continue

        logger.info(f"Summarizing: {article.title}")
        try:
            summary = generate_summary(article.full_article_text)

            doc.reference.update({
                "ai_summary": summary,
                "summarized_at": datetime.utcnow(),
                "summarization_failed": False,
                "error_message": firestore.DELETE_FIELD,
                "last_attempted": datetime.utcnow()
            })

            logger.info("✓ Summary saved")
            summaries_generated.inc()
            success += 1

        except RuntimeError as e:
            msg = str(e).lower()
            if "rate limit" in msg:
                logger.warning("⚠ Rate limited. Sleeping briefly...")
                time.sleep(DELAY_AFTER_RATE_LIMIT)
                continue

            logger.error(f"✗ Failed to summarize ({url}): {e}", exc_info=True)
            doc.reference.update({
                "summarization_failed": True,
                "error_message": str(e),
                "last_attempted": datetime.utcnow()
            })
            summaries_failed.inc()
            failed += 1

    logger.info(f"Done. {success}/{total} summarized. {failed} failed.")
    push_metrics("summarize")


if __name__ == "__main__":
    main()
