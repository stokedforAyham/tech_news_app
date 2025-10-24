"""
llm_client.py

Provides a function to generate summaries from article text using the Groq API
(Mixtral model). Acts as an abstraction layer between application logic
and the LLM provider.

Environment:
    - GROQ_API_KEY must be defined in a .env file or environment variable.

Usage:
    from bites_ai.utils.llm_client import generate_summary
    summary = generate_summary(article_text)
"""

import os
import requests
from dotenv import load_dotenv

load_dotenv()

GROQ_API_URL = "https://api.groq.com/openai/v1/chat/completions"
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
MODEL_NAME = "mistral-saba-24b"

HEADERS = {
    "Authorization": f"Bearer {GROQ_API_KEY}",
    "Content-Type": "application/json"
}

def generate_summary(article_text: str) -> str:
    """
    Generate a 1-3 sentence summary of a news article using the Groq API.
    
    Args:
        article_text (str): The full text content of the article
    
    Returns:
        str: A concise summary of the article.
    
    Raises:
        ValueError: If the GROQ_API_KEY is missin.
        RuntimeError: If the API call fails.
    """
    if not GROQ_API_KEY:
        raise ValueError("Missing GROQ_API_KEY in environment.")

    prompt = (
        "You are an expert AI news summarizer.\n"
        "Summarize the following article in 1–3 sentences. Focus on clarity and relevance.\n\n"
        f"Article:\n{article_text}"
    )

    data = {
        "model": MODEL_NAME,
        "messages": [
            {"role": "system", "content": "You are a concise AI news summarizer."},
            {"role": "user", "content": prompt}
        ],
        "temperature": 0.3
    }

    response = requests.post(GROQ_API_URL, headers=HEADERS, json=data)

    if response.status_code != 200:
        raise RuntimeError(f"Groq API error: {response.status_code} {response.text}")

    return response.json()["choices"][0]["message"]["content"].strip()
