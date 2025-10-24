"""
metrics.py

Defines Prometheus metrics for Bites.ai pipeline stages.
Use these counters in your modules to track operational metrics.

This module should be imported wherever metrics are incremented.
"""

from prometheus_client import Counter

# RSS fetch stage
rss_articles_fetched = Counter(
    "rss_articles_fetched_total",
    "Number of RSS articles successfully fetched"
)

rss_articles_skipped = Counter(
    "rss_articles_skipped_total",
    "Number of RSS entries skipped due to parse/validation errors"
)

# Scraper stage
articles_scraped = Counter(
    "articles_scraped_total",
    "Number of articles successfully scraped"
)

articles_scrape_failed = Counter(
    "articles_scrape_failed_total",
    "Number of articles that failed to scrape"
)

# Summarization stage
summaries_generated = Counter(
    "summaries_generated_total",
    "Number of summaries successfully created"
)

summaries_failed = Counter(
    "summaries_failed_total",
    "Number of summarization attempts that failed"
)
