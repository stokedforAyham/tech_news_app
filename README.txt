# AI News Stories Pipeline

This project fetches, scrapes, summarizes, and prepares AI news stories
for presentation in a mobile-friendly "stories" format.

## Modules

- **fetcher/**: Pulls RSS feeds, stores article metadata in Firestore.
- **scraper/**: Fetches full article text from URLs.
- **summarizer/**: Uses LLM to create short summaries for UI.
- **utils/**: Shared utility functions for Firestore, parsing, scraping, summarization.

## Architecture

1. **Fetcher**: Loads RSS feeds → Firestore with metadata.
2. **Scraper**: Enriches Firestore docs with full text.
3. **Summarizer**: Adds AI-generated summaries and prompts for images.

## Running

Each stage is designed to run independently (e.g. scheduled jobs):

