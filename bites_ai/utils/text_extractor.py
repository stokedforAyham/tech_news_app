"""
text_extractor.py

Utility module providing functions for scraping and extracting the main text
content from a news article given its URL. Encapsulates logic for:

- Downloading and parsing HTML.
- Cleaning and extracting article body text.
- Handling site-specific adjustments if needed.

Can be swapped out or extended with other extraction libraries
or custom scrapers per source.

Usage:
    from utils.text_extractor import scrape_article_text
    text = scrape_article_text(url)
"""

from newspaper import Article
import trafilatura

def scrape_article_text(url: str) -> str:
    """
    Extract the main article body text from a given URL.

    Attempts to use `newspaper3k` first, and falls back to `trafilatura` if needed.

    Args:
        url (str): The URL of the new article to scrape.

    Returns:
        str: The cleaned article text, or None if extraction fails.
    """
    try:
        article = Article(url)
        article.download()
        article.parse()
        text = article.text.strip()
        if text:
            return text
    except Exception as e:
        print(f"Primary scrape failed for {url}: {e}")

    # --- Fallback extraction via trafilatura ---
    try:
        print(f"Attempting fallback extraction via trafilatura for {url}...")
        downloaded = trafilatura.fetch_url(url)
        if downloaded:
            extracted = trafilatura.extract(downloaded)
            if extracted:
                return extracted.strip()
    except Exception as e:
        print(f"Fallback scrape failed for {url}: {e}")

    # If both methods fail, return None so caller can log/flag it
    return None
