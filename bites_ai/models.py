# bites_ai/models.py

from pydantic import BaseModel, HttpUrl, Field
from typing import Optional
from datetime import datetime


class RSSItem(BaseModel):
    source_name: str
    source_rss_url: HttpUrl
    source_article_url: HttpUrl
    title: str
    description: str
    published_date: datetime

    fetched_at: datetime = Field(default_factory=datetime.utcnow)
    ai_summary: Optional[str] = None
    full_article_text: Optional[str] = None
    image_prompt: Optional[str] = None
    generated_image_url: Optional[HttpUrl] = None
    expiry_date: Optional[datetime] = None
    is_active: bool = True


class ScrapedArticle(RSSItem):
    full_article_text: Optional[str] = None
    scraped_at: Optional[datetime] = None
    scrape_failed: Optional[bool] = False


class SummarizedArticle(ScrapedArticle):
    ai_summary: Optional[str] = None
    summarized_at: Optional[datetime] = None
    summarization_failed: Optional[bool] = False
    error_message: Optional[str] = None
    last_attempted: Optional[datetime] = None